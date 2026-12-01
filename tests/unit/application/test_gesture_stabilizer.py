import unittest

from src.aircontrol.application.services.gesture_stabilizer import GestureStabilizer
from src.aircontrol.domain.models.gesture import Gesture, GestureType


def create_gesture(gesture_type: GestureType, timestamp: float) -> Gesture:
    return Gesture(gesture_type=gesture_type, confidence=0.9, timestamp=timestamp)


class GestureStabilizerTests(unittest.TestCase):
    def test_waits_until_candidate_reaches_minimum_occurrences(self) -> None:
        stabilizer = GestureStabilizer(history_size=5, minimum_occurrences=3)

        results = [
            stabilizer.update(create_gesture(GestureType.FIST, 1.0)),
            stabilizer.update(create_gesture(GestureType.INDEX_UP, 2.0)),
            stabilizer.update(create_gesture(GestureType.FIST, 3.0)),
            stabilizer.update(create_gesture(GestureType.FIST, 4.0)),
        ]

        self.assertEqual(
            [result.gesture_type for result in results],
            [
                GestureType.NONE,
                GestureType.NONE,
                GestureType.NONE,
                GestureType.FIST,
            ],
        )

    def test_does_not_keep_stale_gesture_after_it_leaves_stability_threshold(
        self,
    ) -> None:
        stabilizer = GestureStabilizer(history_size=3, minimum_occurrences=2)

        self.assertIs(
            stabilizer.update(create_gesture(GestureType.FIST, 1.0)).gesture_type,
            GestureType.NONE,
        )
        self.assertIs(
            stabilizer.update(create_gesture(GestureType.FIST, 2.0)).gesture_type,
            GestureType.FIST,
        )
        self.assertIs(
            stabilizer.update(create_gesture(GestureType.INDEX_UP, 3.0)).gesture_type,
            GestureType.FIST,
        )

        result = stabilizer.update(create_gesture(GestureType.PINCH, 4.0))

        self.assertIs(result.gesture_type, GestureType.NONE)
        self.assertEqual(result.timestamp, 4.0)

    def test_switches_only_after_new_gesture_is_stable(self) -> None:
        stabilizer = GestureStabilizer(history_size=3, minimum_occurrences=2)
        stabilizer.update(create_gesture(GestureType.FIST, 1.0))
        stabilizer.update(create_gesture(GestureType.FIST, 2.0))

        self.assertIs(
            stabilizer.update(create_gesture(GestureType.INDEX_UP, 3.0)).gesture_type,
            GestureType.FIST,
        )
        result = stabilizer.update(create_gesture(GestureType.INDEX_UP, 4.0))

        self.assertIs(result.gesture_type, GestureType.INDEX_UP)

    def test_none_candidate_resets_history_and_stable_gesture(self) -> None:
        stabilizer = GestureStabilizer(history_size=3, minimum_occurrences=2)
        stabilizer.update(create_gesture(GestureType.FIST, 1.0))
        stable = stabilizer.update(create_gesture(GestureType.FIST, 2.0))
        self.assertIs(stable.gesture_type, GestureType.FIST)

        none_gesture = create_gesture(GestureType.NONE, 3.0)
        result = stabilizer.update(none_gesture)

        self.assertIs(result, none_gesture)
        self.assertIs(
            stabilizer.update(create_gesture(GestureType.FIST, 4.0)).gesture_type,
            GestureType.NONE,
        )


if __name__ == "__main__":
    unittest.main()
