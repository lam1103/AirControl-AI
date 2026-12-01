"""DTO chứa kết quả xử lý một frame."""

from dataclasses import dataclass

from ...domain.models.gesture import Gesture
from ...domain.models.hand import Hand


@dataclass
class FrameResult:
    """Kết quả phát hiện bàn tay và cử chỉ trên một frame."""

    hands: list[Hand]
    gesture: Gesture
    is_hand_detected: bool

    def __post_init__(self) -> None:
        if self.is_hand_detected != bool(self.hands):
            raise ValueError("is_hand_detected phải khớp với danh sách hands")
