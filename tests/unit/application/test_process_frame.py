import unittest
from unittest.mock import Mock

import numpy as np

from src.aircontrol.application.dto.frame_result import FrameResult
from src.aircontrol.application.services.gesture_service import GestureService
from src.aircontrol.application.services.gesture_stabilizer import GestureStabilizer
from src.aircontrol.application.use_cases.process_frame import ProcessFrameUseCase
from src.aircontrol.domain.interfaces.hand_detector_interface import (
    HandDetectorInterface,
)
from src.aircontrol.domain.models.gesture import Gesture, GestureType
from src.aircontrol.domain.models.hand import Hand, Landmark
from src.aircontrol.domain.services.gesture_rules import GestureRules


def create_hand(confidence: float = 0.9) -> Hand:
    """Tạo bàn tay giả lập đủ 21 landmark cho kiểm thử."""
    landmarks = tuple(Landmark(0.5, 0.5, 0.0) for _ in range(21))
    return Hand(landmarks, handedness="Right", confidence=confidence)


class ProcessFrameUseCaseTests(unittest.TestCase):
    def test_returns_hands_and_recognized_stable_gesture(self) -> None:
        frame = np.zeros((2, 2, 3), dtype=np.uint8)
        hand = create_hand()
        detector = Mock(spec=HandDetectorInterface)
        detector.detect.return_value = [hand]
        gesture_service = Mock()
        expected_gesture = Gesture(GestureType.FIST, 0.9, 12.0)
        gesture_service.recognize.return_value = expected_gesture
        use_case = ProcessFrameUseCase(detector, gesture_service, clock=lambda: 5.0)

        result = use_case.execute(frame)

        self.assertIsInstance(result, FrameResult)
        self.assertEqual(result.hands, [hand])
        self.assertTrue(result.is_hand_detected)
        self.assertIs(result.gesture, expected_gesture)
        detector.detect.assert_called_once_with(frame)
        gesture_service.recognize.assert_called_once_with(hand)
        gesture_service.reset.assert_not_called()

    def test_resets_gesture_service_and_returns_none_when_no_hand(self) -> None:
        detector = Mock(spec=HandDetectorInterface)
        detector.detect.return_value = []
        gesture_service = Mock()
        use_case = ProcessFrameUseCase(detector, gesture_service, clock=lambda: 8.5)

        result = use_case.execute(np.zeros((2, 2, 3), dtype=np.uint8))

        self.assertEqual(result.hands, [])
        self.assertFalse(result.is_hand_detected)
        self.assertIs(result.gesture.gesture_type, GestureType.NONE)
        self.assertEqual(result.gesture.timestamp, 8.5)
        gesture_service.reset.assert_called_once_with()
        gesture_service.recognize.assert_not_called()

    def test_uses_highest_confidence_hand_if_detector_returns_many(self) -> None:
        hands = [create_hand(0.4), create_hand(0.95)]
        detector = Mock(spec=HandDetectorInterface)
        detector.detect.return_value = hands
        gesture_service = Mock()
        gesture_service.recognize.return_value = Gesture(GestureType.FIST, 0.95, 1.0)
        use_case = ProcessFrameUseCase(detector, gesture_service)

        result = use_case.execute(np.zeros((2, 2, 3), dtype=np.uint8))

        self.assertEqual(result.hands, hands)
        gesture_service.recognize.assert_called_once_with(hands[1])

    def test_integrates_rules_and_stabilizer_over_multiple_frames(self) -> None:
        points = [Landmark(0.5, 0.5, 0.0) for _ in range(21)]
        points[0] = Landmark(0.5, 0.9, 0.0)
        points[6] = Landmark(0.35, 0.5, 0.0)
        points[8] = Landmark(0.35, 0.15, 0.0)
        points[10] = Landmark(0.45, 0.48, 0.0)
        points[12] = Landmark(0.52, 0.7, 0.0)
        points[14] = Landmark(0.55, 0.5, 0.0)
        points[16] = Landmark(0.58, 0.7, 0.0)
        points[18] = Landmark(0.65, 0.55, 0.0)
        points[20] = Landmark(0.62, 0.75, 0.0)
        hand = Hand(tuple(points), handedness="Right", confidence=0.9)
        detector = Mock(spec=HandDetectorInterface)
        detector.detect.return_value = [hand]
        gesture_service = GestureService(
            rules=GestureRules(),
            stabilizer=GestureStabilizer(history_size=3, minimum_occurrences=2),
            clock=lambda: 10.0,
        )
        use_case = ProcessFrameUseCase(detector, gesture_service, clock=lambda: 0.0)
        frame = np.zeros((2, 2, 3), dtype=np.uint8)

        first_result = use_case.execute(frame)
        second_result = use_case.execute(frame)

        self.assertIs(first_result.gesture.gesture_type, GestureType.NONE)
        self.assertIs(second_result.gesture.gesture_type, GestureType.INDEX_UP)


if __name__ == "__main__":
    unittest.main()
