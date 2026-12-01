"""Bộ lọc ổn định kết quả nhận diện cử chỉ."""

from collections import Counter, deque

from ...domain.models.gesture import Gesture, GestureType


class GestureStabilizer:
    """Chỉ chấp nhận cử chỉ xuất hiện đủ lần trong cửa sổ frame gần nhất."""

    def __init__(self, history_size: int = 5, minimum_occurrences: int = 3) -> None:
        if history_size <= 0:
            raise ValueError("history_size phải lớn hơn 0")
        if not 1 <= minimum_occurrences <= history_size:
            raise ValueError(
                "minimum_occurrences phải nằm trong khoảng từ 1 đến history_size"
            )
        self._history_size = history_size
        self._minimum_occurrences = minimum_occurrences
        self._history: deque[Gesture] = deque(maxlen=history_size)
        self._stable_gesture: Gesture | None = None

    def update(self, gesture: Gesture) -> Gesture:
        """Cập nhật lịch sử và trả cử chỉ ổn định gần nhất."""
        if gesture.gesture_type is GestureType.NONE:
            self.reset()
            return gesture

        self._history.append(gesture)
        occurrences = Counter(item.gesture_type for item in self._history)
        if occurrences[gesture.gesture_type] >= self._minimum_occurrences:
            self._stable_gesture = gesture
        elif (
            self._stable_gesture is not None
            and occurrences[self._stable_gesture.gesture_type]
            < self._minimum_occurrences
        ):
            # Không giữ lại cử chỉ cũ nếu nó không còn đủ ổn định trong cửa sổ.
            self._stable_gesture = None

        if self._stable_gesture is not None:
            return self._stable_gesture
        return Gesture(
            gesture_type=GestureType.NONE,
            confidence=0.0,
            timestamp=gesture.timestamp,
        )

    def reset(self) -> None:
        """Xóa lịch sử và cử chỉ đã ổn định."""
        self._history.clear()
        self._stable_gesture = None
