import unittest
from unittest.mock import Mock

from src.aircontrol.application.services.gesture_service import GestureService
from src.aircontrol.application.services.gesture_stabilizer import GestureStabilizer
from src.aircontrol.domain.models.gesture import Gesture, GestureType
from src.aircontrol.domain.models.hand import Hand, Landmark
from src.aircontrol.domain.services.gesture_rules import GestureRules


def create_hand(confidence: float = 0.85) -> Hand:
    landmarks = tuple(Landmark(0.5, 0.5, 0.0) for _ in range(21))
    return Hand(landmarks, handedness="Right", confidence=confidence)


class GestureServiceTests(unittest.TestCase):
    def test_recognize_builds_candidate_and_returns_stabilized_result(self) -> None:
        hand = create_hand(confidence=0.82)
        rules = Mock(spec=GestureRules)
        rules.recognize.return_value = GestureType.PINCH
        stabilizer = Mock(spec=GestureStabilizer)
        expected = Gesture(GestureType.PINCH, 0.82, 12.5)
        stabilizer.update.return_value = expected
        service = GestureService(
            rules=rules,
            stabilizer=stabilizer,
            clock=lambda: 12.5,
        )

        result = service.recognize(hand)

        self.assertIs(result, expected)
        rules.recognize.assert_called_once_with(hand)
        stabilizer.update.assert_called_once_with(
            Gesture(
                gesture_type=GestureType.PINCH,
                confidence=hand.confidence,
                timestamp=12.5,
            )
        )

    def test_reset_clears_stabilizer_without_calling_recognition_rules(self) -> None:
        rules = Mock(spec=GestureRules)
        stabilizer = Mock(spec=GestureStabilizer)
        service = GestureService(rules=rules, stabilizer=stabilizer)

        service.reset()

        stabilizer.reset.assert_called_once_with()
        rules.recognize.assert_not_called()

    def test_default_stabilizer_requires_repeated_recognition_and_restarts_after_reset(
        self,
    ) -> None:
        hand = create_hand()
        rules = Mock(spec=GestureRules)
        rules.recognize.return_value = GestureType.FIST
        service = GestureService(rules=rules, clock=lambda: 1.0)

        initial_results = [service.recognize(hand) for _ in range(3)]
        service.reset()
        result_after_reset = service.recognize(hand)

        self.assertEqual(
            [result.gesture_type for result in initial_results],
            [GestureType.NONE, GestureType.NONE, GestureType.FIST],
        )
        self.assertIs(result_after_reset.gesture_type, GestureType.NONE)
        self.assertEqual(rules.recognize.call_count, 4)


if __name__ == "__main__":
    unittest.main()
