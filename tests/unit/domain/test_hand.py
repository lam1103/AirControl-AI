import unittest
from dataclasses import FrozenInstanceError

from src.aircontrol.domain.models.hand import HAND_LANDMARK_COUNT, Hand, Landmark


class LandmarkTests(unittest.TestCase):
    def test_landmark_is_immutable_and_stores_coordinates(self) -> None:
        landmark = Landmark(x=0.25, y=0.75, z=-0.1)

        self.assertEqual((landmark.x, landmark.y, landmark.z), (0.25, 0.75, -0.1))
        with self.assertRaises(FrozenInstanceError):
            landmark.x = 0.5


class HandTests(unittest.TestCase):
    def setUp(self) -> None:
        self.landmarks = tuple(
            Landmark(x=0.5, y=0.5, z=0.0)
            for _ in range(HAND_LANDMARK_COUNT)
        )

    def test_hand_stores_landmarks_handedness_and_confidence(self) -> None:
        hand = Hand(
            landmarks=self.landmarks,
            handedness="Right",
            confidence=0.9,
        )

        self.assertEqual(hand.landmarks, self.landmarks)
        self.assertEqual(hand.handedness, "Right")
        self.assertEqual(hand.confidence, 0.9)
        with self.assertRaises(FrozenInstanceError):
            hand.confidence = 0.5

    def test_hand_allows_unknown_handedness_and_confidence_boundaries(self) -> None:
        self.assertIsNone(
            Hand(self.landmarks, handedness=None, confidence=0.0).handedness
        )
        self.assertEqual(
            Hand(self.landmarks, handedness="Left", confidence=1.0).confidence,
            1.0,
        )

    def test_hand_requires_exactly_21_landmarks(self) -> None:
        with self.assertRaisesRegex(ValueError, "exactly 21"):
            Hand(self.landmarks[:-1], handedness="Left", confidence=0.8)

    def test_hand_requires_an_immutable_tuple_of_landmarks(self) -> None:
        with self.assertRaisesRegex(TypeError, "must be a tuple"):
            Hand(list(self.landmarks), handedness="Left", confidence=0.8)

        invalid_landmarks = (object(),) + self.landmarks[1:]
        with self.assertRaisesRegex(TypeError, "only Landmark"):
            Hand(invalid_landmarks, handedness="Left", confidence=0.8)

    def test_hand_validates_handedness_and_confidence(self) -> None:
        with self.assertRaisesRegex(ValueError, "handedness"):
            Hand(self.landmarks, handedness="Unknown", confidence=0.8)

        for confidence in (-0.1, 1.1, float("nan"), float("inf")):
            with self.subTest(confidence=confidence):
                with self.assertRaisesRegex(ValueError, "confidence"):
                    Hand(
                        self.landmarks,
                        handedness="Left",
                        confidence=confidence,
                    )


if __name__ == "__main__":
    unittest.main()
