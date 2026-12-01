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

    def test_get_finger_states_maps_finger_names_to_open_state(self) -> None:
        rules = GestureRules()
        cases = (
            (
                "fist",
                {
                    "thumb": False,
                    "index": False,
                    "middle": False,
                    "ring": False,
                    "pinky": False,
                },
            ),
            (
                "index",
                {
                    "thumb": False,
                    "index": True,
                    "middle": False,
                    "ring": False,
                    "pinky": False,
                },
            ),
            (
                "two_fingers",
                {
                    "thumb": False,
                    "index": True,
                    "middle": True,
                    "ring": False,
                    "pinky": False,
                },
            ),
            (
                "open_palm",
                {
                    "thumb": True,
                    "index": True,
                    "middle": True,
                    "ring": True,
                    "pinky": True,
                },
            ),
        )

        for shape, expected_states in cases:
            with self.subTest(hand_shape=shape):
                self.assertEqual(
                    rules.get_finger_states(self.create_hand(shape)),
                    expected_states,
                )

    def test_get_finger_states_can_identify_each_finger_independently(self) -> None:
        rules = GestureRules()
        base_points = list(self.create_hand("fist").landmarks)
        cases = (
            (4, (0.2, 0.45), "thumb"),
            (8, (0.35, 0.1), "index"),
            (12, (0.45, 0.1), "middle"),
            (16, (0.55, 0.1), "ring"),
            (20, (0.65, 0.1), "pinky"),
        )

        for tip_index, position, extended_finger in cases:
            with self.subTest(finger=extended_finger):
                points = base_points.copy()
                points[tip_index] = Landmark(*position, z=0.0)
                hand = Hand(tuple(points), handedness="Right", confidence=0.9)
                states = rules.get_finger_states(hand)
                self.assertTrue(states[extended_finger])
                self.assertEqual(
                    sum(states.values()),
                    1,
                    "Chỉ ngón được đưa vào tư thế duỗi mới được báo mở",
                )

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

    def test_pinch_is_detected_when_thumb_and_index_tips_are_close(self) -> None:
        rules = GestureRules()

        self.assertTrue(rules.is_pinch(self.create_hand("pinch")))
        self.assertIs(
            rules.recognize(self.create_hand("pinch")),
            GestureType.PINCH,
        )
        self.assertFalse(rules.is_pinch(self.create_hand("index")))

    def test_pinch_uses_palm_relative_threshold(self) -> None:
        rules = GestureRules(pinch_distance_ratio=0.35)
        base_hand = self.create_hand("pinch")
        origin = base_hand.landmarks[0]
        scaled_hand = Hand(
            landmarks=tuple(
                Landmark(
                    origin.x + (point.x - origin.x) * 2,
                    origin.y + (point.y - origin.y) * 2,
                    origin.z + (point.z - origin.z) * 2,
                )
                for point in base_hand.landmarks
            ),
            handedness=base_hand.handedness,
            confidence=base_hand.confidence,
        )

        self.assertTrue(rules.is_pinch(base_hand))
        self.assertTrue(rules.is_pinch(scaled_hand))

    def test_pinch_returns_false_when_palm_scale_is_zero(self) -> None:
        point = Landmark(0.5, 0.5, 0.0)
        hand = Hand((point,) * 21, handedness="Right", confidence=0.9)

        self.assertFalse(GestureRules().is_pinch(hand))

    def test_fist_is_detected_when_all_fingers_are_folded(self) -> None:
        rules = GestureRules()
        fist = self.create_hand("fist")

        self.assertEqual(
            rules.get_finger_states(fist),
            {
                "thumb": False,
                "index": False,
                "middle": False,
                "ring": False,
                "pinky": False,
            },
        )
        self.assertTrue(rules.is_fist(fist))
        self.assertFalse(rules.is_pinch(fist))
        self.assertIs(rules.recognize(fist), GestureType.FIST)

    def test_open_hand_or_partially_closed_hand_is_not_fist(self) -> None:
        rules = GestureRules()

        for shape in ("index", "two_fingers", "open_palm", "pinch"):
            with self.subTest(hand_shape=shape):
                self.assertFalse(rules.is_fist(self.create_hand(shape)))

    def test_open_palm_requires_all_five_fingers_to_be_extended(self) -> None:
        rules = GestureRules()
        open_palm = self.create_hand("open_palm")

        self.assertEqual(
            rules.get_finger_states(open_palm),
            {
                "thumb": True,
                "index": True,
                "middle": True,
                "ring": True,
                "pinky": True,
            },
        )
        self.assertTrue(rules.is_open_palm(open_palm))
        self.assertIs(rules.recognize(open_palm), GestureType.OPEN_PALM)

    def test_fist_and_partially_open_hands_are_not_open_palm(self) -> None:
        rules = GestureRules()

        for shape in ("fist", "index", "two_fingers", "pinch"):
            with self.subTest(hand_shape=shape):
                hand = self.create_hand(shape)
                self.assertFalse(rules.is_open_palm(hand))
                self.assertIsNot(rules.recognize(hand), GestureType.OPEN_PALM)

    def test_two_fingers_requires_index_and_middle_only(self) -> None:
        rules = GestureRules()
        two_fingers = self.create_hand("two_fingers")

        self.assertEqual(
            rules.get_finger_states(two_fingers),
            {
                "thumb": False,
                "index": True,
                "middle": True,
                "ring": False,
                "pinky": False,
            },
        )
        self.assertTrue(rules.is_two_fingers(two_fingers))
        self.assertIs(rules.recognize(two_fingers), GestureType.TWO_FINGERS)

    def test_other_finger_combinations_are_not_two_fingers(self) -> None:
        rules = GestureRules()
        index_only = self.create_hand("index")
        fist_points = list(self.create_hand("fist").landmarks)
        fist_points[8] = Landmark(0.35, 0.1, 0.0)
        fist_points[16] = Landmark(0.55, 0.1, 0.0)
        index_and_ring = Hand(tuple(fist_points), "Right", 0.9)

        for hand in (index_only, index_and_ring, self.create_hand("open_palm")):
            with self.subTest(states=rules.get_finger_states(hand)):
                self.assertFalse(rules.is_two_fingers(hand))
                self.assertIsNot(rules.recognize(hand), GestureType.TWO_FINGERS)

    def test_index_up_requires_index_to_be_the_only_open_finger(self) -> None:
        rules = GestureRules()
        index_only = self.create_hand("index")
        self.assertIs(rules.recognize(index_only), GestureType.INDEX_UP)

        points = list(index_only.landmarks)
        points[16] = Landmark(0.55, 0.1, 0.0)
        index_and_ring = Hand(tuple(points), "Right", 0.9)
        self.assertIs(rules.recognize(index_and_ring), GestureType.NONE)

        self.assertIs(
            rules.recognize(self.create_hand("two_fingers")),
            GestureType.TWO_FINGERS,
        )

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
