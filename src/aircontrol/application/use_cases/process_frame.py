"""Use case điều phối việc xử lý một frame hình ảnh."""

from time import monotonic
from typing import Callable

import numpy as np

from ...domain.interfaces.hand_detector_interface import HandDetectorInterface
from ...domain.models.gesture import Gesture, GestureType
from ..dto.frame_result import FrameResult
from ..services.gesture_service import GestureService


class ProcessFrameUseCase:
    """Phát hiện bàn tay, nhận diện cử chỉ và tạo kết quả cho Presentation."""

    def __init__(
        self,
        hand_detector: HandDetectorInterface,
        gesture_service: GestureService,
        clock: Callable[[], float] = monotonic,
    ) -> None:
        self._hand_detector = hand_detector
        self._gesture_service = gesture_service
        self._clock = clock

    def execute(self, frame: np.ndarray) -> FrameResult:
        """Xử lý một frame; khi không có tay, reset gesture và trả NONE."""
        hands = self._hand_detector.detect(frame)
        if not hands:
            self._gesture_service.reset()
            gesture = Gesture(
                gesture_type=GestureType.NONE,
                confidence=0.0,
                timestamp=self._clock(),
            )
        else:
            # SDD giới hạn detector một bàn tay; nếu có nhiều kết quả thì dùng tay rõ nhất.
            hand = max(hands, key=lambda detected_hand: detected_hand.confidence)
            gesture = self._gesture_service.recognize(hand)

        return FrameResult(
            hands=hands,
            gesture=gesture,
            is_hand_detected=bool(hands),
        )
