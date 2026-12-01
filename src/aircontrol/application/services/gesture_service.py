"""Dịch vụ ứng dụng nhận diện và ổn định cử chỉ."""

from collections.abc import Callable
from time import monotonic

from ...domain.models.gesture import Gesture
from ...domain.models.hand import Hand
from ...domain.services.gesture_rules import GestureRules
from .gesture_stabilizer import GestureStabilizer


class GestureService:
    """Điều phối quy tắc nhận diện và bộ ổn định cử chỉ."""

    def __init__(
        self,
        rules: GestureRules | None = None,
        stabilizer: GestureStabilizer | None = None,
        clock: Callable[[], float] = monotonic,
    ) -> None:
        self._rules = rules if rules is not None else GestureRules()
        self._stabilizer = (
            stabilizer if stabilizer is not None else GestureStabilizer()
        )
        self._clock = clock

    def recognize(self, hand: Hand) -> Gesture:
        """Nhận diện cử chỉ từ bàn tay và trả kết quả đã ổn định."""
        candidate = Gesture(
            gesture_type=self._rules.recognize(hand),
            confidence=hand.confidence,
            timestamp=self._clock(),
        )
        return self._stabilizer.update(candidate)

    def reset(self) -> None:
        """Xóa lịch sử ổn định khi không còn bàn tay."""
        self._stabilizer.reset()
