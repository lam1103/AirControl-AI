"""Quy tắc nhận diện cử chỉ độc lập với thư viện Computer Vision."""

from math import isfinite, sqrt

from ..models.gesture import GestureType
from ..models.hand import Hand, Landmark

_WRIST = 0
_THUMB_TIP = 4
_INDEX_PIP = 6
_INDEX_TIP = 8
_MIDDLE_MCP = 9
_MIDDLE_PIP = 10
_MIDDLE_TIP = 12
_RING_MCP = 13
_RING_PIP = 14
_RING_TIP = 16
_PINKY_MCP = 17
_PINKY_PIP = 18
_PINKY_TIP = 20
_THUMB_IP = 3


class GestureRules:
    """Phân loại cử chỉ bằng quan hệ hình học giữa các landmarks."""

    def __init__(self, pinch_distance_ratio: float = 0.35) -> None:
        if not isfinite(pinch_distance_ratio) or pinch_distance_ratio <= 0:
            raise ValueError("pinch_distance_ratio phải là số hữu hạn lớn hơn 0")
        self._pinch_distance_ratio = pinch_distance_ratio

    @staticmethod
    def calculate_distance(point_a: Landmark, point_b: Landmark) -> float:
        """Tính khoảng cách Euclid 3D giữa hai landmark."""
        delta_x = point_a.x - point_b.x
        delta_y = point_a.y - point_b.y
        delta_z = point_a.z - point_b.z

        # Dùng công thức Euclid 3D để tính cả độ sâu z của landmark.
        return sqrt(delta_x**2 + delta_y**2 + delta_z**2)

    def get_finger_states(self, hand: Hand) -> tuple[bool, bool, bool, bool, bool]:
        """Trả trạng thái duỗi theo thứ tự ngón cái đến ngón út."""
        points = hand.landmarks
        wrist = points[_WRIST]
        finger_pairs = (
            (_INDEX_PIP, _INDEX_TIP),
            (_MIDDLE_PIP, _MIDDLE_TIP),
            (_RING_PIP, _RING_TIP),
            (_PINKY_PIP, _PINKY_TIP),
        )
        fingers_extended = tuple(
            self.calculate_distance(wrist, points[tip])
            > self.calculate_distance(wrist, points[pip])
            for pip, tip in finger_pairs
        )

        # So sánh khoảng cách quanh khớp út để giảm phụ thuộc vào kích thước bàn tay.
        thumb_extended = self.calculate_distance(
            points[_THUMB_TIP], points[_PINKY_MCP]
        ) > self.calculate_distance(points[_THUMB_IP], points[_PINKY_MCP])
        return (thumb_extended, *fingers_extended)

    def recognize(self, hand: Hand) -> GestureType:
        """Trả loại cử chỉ phù hợp nhất với một bàn tay."""
        points = hand.landmarks
        palm_scale = self.calculate_distance(points[_WRIST], points[_MIDDLE_MCP])
        if palm_scale > 0:
            pinch_ratio = (
                self.calculate_distance(points[_THUMB_TIP], points[_INDEX_TIP])
                / palm_scale
            )
            if pinch_ratio <= self._pinch_distance_ratio:
                return GestureType.PINCH

        states = self.get_finger_states(hand)
        if all(states):
            return GestureType.OPEN_PALM
        if not any(states):
            return GestureType.FIST
        if states == (False, True, False, False, False):
            return GestureType.INDEX_UP
        if states == (False, True, True, False, False):
            return GestureType.TWO_FINGERS
        return GestureType.NONE
