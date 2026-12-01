"""Mô hình miền biểu diễn cử chỉ tay."""

from dataclasses import dataclass
from enum import Enum
import math


class GestureType(str, Enum):
    """Các loại cử chỉ được hỗ trợ trong phiên bản MVP."""

    INDEX_UP = "INDEX_UP"
    PINCH = "PINCH"
    FIST = "FIST"
    OPEN_PALM = "OPEN_PALM"
    TWO_FINGERS = "TWO_FINGERS"
    NONE = "NONE"


@dataclass(frozen=True)
class Gesture:
    """Kết quả nhận diện cử chỉ cùng độ tin cậy và thời điểm."""

    gesture_type: GestureType
    confidence: float
    timestamp: float

    def __post_init__(self) -> None:
        if not isinstance(self.gesture_type, GestureType):
            raise TypeError("gesture_type phải là một giá trị GestureType")
        if not math.isfinite(self.confidence) or not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence phải là số hữu hạn trong khoảng từ 0 đến 1")
        if not math.isfinite(self.timestamp):
            raise ValueError("timestamp phải là số hữu hạn")
