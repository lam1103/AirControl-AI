import unittest

from src.aircontrol.domain.models.gesture import GestureType
from src.aircontrol.domain.models.hand import Hand, Landmark
from src.aircontrol.domain.services.gesture_rules import GestureRules


class GestureRulesTests(unittest.TestCase):
    def test_calculate_distance_uses_all_three_coordinates(self) -> None:
        point_a = Landmark(1.0, 2.0, 3.0)
        point_b = Landmark(4.0, 6.0, 15.0)

        self.assertEqual(GestureRules.calculate_distance(point_a, point_b), 13.0)
        self.assertEqual(
            GestureRules.calculate_distance(point_b, point_a),
            GestureRules.calculate_distance(point_a, point_b),
        )
        self.assertEqual(GestureRules.calculate_distance(point_a, point_a), 0.0)

    def create_hand(self, gesture: str) -> Hand:
        points = [Landmark(0.5, 0.5, 0.0) for _ in range(21)]
        placements = {
            0: (0.5, 0.9),
            3: (0.45, 0.6),
            4: (0.55, 0.65),
            5: (0.35, 0.65),
            6: (0.35, 0.5),
            8: (0.42, 0.7),
            9: (0.45, 0.6),
            10: (0.45, 0.48),
            12: (0.52, 0.7),
            13: (0.55, 0.65),
            14: (0.55, 0.5),
            16: (0.58, 0.7),
            17: (0.65, 0.7),
            18: (0.65, 0.55),
            20: (0.62, 0.75),
        }
        for index, (x, y) in placements.items():
            points[index] = Landmark(x, y, 0.0)

        if gesture in {"index", "two_fingers", "open_palm"}:
            points[8] = Landmark(0.35, 0.15, 0.0)
        if gesture in {"two_fingers", "open_palm"}:
            points[12] = Landmark(0.45, 0.1, 0.0)
        if gesture == "open_palm":
            points[16] = Landmark(0.55, 0.15, 0.0)
            points[20] = Landmark(0.65, 0.2, 0.0)
            points[3] = Landmark(0.42, 0.55, 0.0)
            points[4] = Landmark(0.2, 0.45, 0.0)
        if gesture == "pinch":
            points[8] = Landmark(0.35, 0.15, 0.0)
            points[4] = Landmark(0.36, 0.16, 0.0)

        return Hand(tuple(points), handedness="Right", confidence=0.9)

    def test_recognizes_supported_gestures(self) -> None:
        rules = GestureRules()
        cases = (
            ("index", GestureType.INDEX_UP),
            ("two_fingers", GestureType.TWO_FINGERS),
            ("open_palm", GestureType.OPEN_PALM),
            ("fist", GestureType.FIST),
            ("pinch", GestureType.PINCH),
        )

        for shape, expected in cases:
            with self.subTest(gesture=shape):
                self.assertIs(rules.recognize(self.create_hand(shape)), expected)

    def test_unknown_pattern_returns_none(self) -> None:
        rules = GestureRules()
        hand = self.create_hand("index")
        points = list(hand.landmarks)
        points[12] = Landmark(0.45, 0.1, 0.0)
        points[16] = Landmark(0.55, 0.15, 0.0)

        self.assertIs(
            rules.recognize(Hand(tuple(points), "Right", 0.9)),
            GestureType.NONE,
        )

    def test_pinch_threshold_must_be_finite_and_positive(self) -> None:
        for threshold in (0.0, -0.1, float("inf")):
            with self.subTest(threshold=threshold):
                with self.assertRaises(ValueError):
                    GestureRules(pinch_distance_ratio=threshold)


if __name__ == "__main__":
    unittest.main()
