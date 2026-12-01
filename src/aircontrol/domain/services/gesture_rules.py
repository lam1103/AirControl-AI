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

    def get_finger_states(self, hand: Hand) -> dict[str, bool]:
        """Trả trạng thái từng ngón theo tên; True là mở, False là gập."""
        points = hand.landmarks
        wrist = points[_WRIST]
        finger_pairs = (
            (_INDEX_PIP, _INDEX_TIP),
            (_MIDDLE_PIP, _MIDDLE_TIP),
            (_RING_PIP, _RING_TIP),
            (_PINKY_PIP, _PINKY_TIP),
        )
        # Đầu ngón xa cổ tay hơn khớp PIP thì xem ngón đó đang duỗi.
        fingers_extended = tuple(
            self.calculate_distance(wrist, points[tip])
            > self.calculate_distance(wrist, points[pip])
            for pip, tip in finger_pairs
        )

        # Ngón cái duỗi khi đầu ngón vượt ra ngoài khớp IP theo hướng khớp út.
        thumb_extended = self.calculate_distance(
            points[_THUMB_TIP], points[_PINKY_MCP]
        ) > self.calculate_distance(points[_THUMB_IP], points[_PINKY_MCP])
        return {
            "thumb": thumb_extended,
            "index": fingers_extended[0],
            "middle": fingers_extended[1],
            "ring": fingers_extended[2],
            "pinky": fingers_extended[3],
        }

    def is_pinch(self, hand: Hand) -> bool:
        """Kiểm tra đầu ngón cái và ngón trỏ có chụm gần nhau hay không."""
        points = hand.landmarks
        palm_scale = self.calculate_distance(points[_WRIST], points[_MIDDLE_MCP])
        if palm_scale == 0:
            return False

        fingertip_distance = self.calculate_distance(
            points[_THUMB_TIP], points[_INDEX_TIP]
        )
        # Chuẩn hóa theo lòng bàn tay để ngưỡng pinch ít phụ thuộc kích thước tay.
        return fingertip_distance / palm_scale <= self._pinch_distance_ratio

    def is_fist(self, hand: Hand) -> bool:
        """Kiểm tra nắm tay khi cả năm ngón đều được xác định là gập."""
        return self._all_fingers_folded(self.get_finger_states(hand))

    def is_open_palm(self, hand: Hand) -> bool:
        """Kiểm tra bàn tay mở khi cả năm ngón đều được xác định là duỗi."""
        return self._all_fingers_extended(self.get_finger_states(hand))

    def is_two_fingers(self, hand: Hand) -> bool:
        """Kiểm tra chỉ ngón trỏ và ngón giữa đang mở."""
        return self._is_two_finger_pattern(self.get_finger_states(hand))

    @staticmethod
    def _all_fingers_folded(states: dict[str, bool]) -> bool:
        """Trả về True khi tất cả trạng thái ngón tay đều là gập."""
        return not any(states.values())

    @staticmethod
    def _all_fingers_extended(states: dict[str, bool]) -> bool:
        """Trả về True khi cả năm trạng thái ngón tay đều là mở."""
        return all(states.values())

    @staticmethod
    def _is_two_finger_pattern(states: dict[str, bool]) -> bool:
        """Chỉ chấp nhận ngón trỏ và ngón giữa mở, ba ngón còn lại gập."""
        return (
            states["index"]
            and states["middle"]
            and not states["thumb"]
            and not states["ring"]
            and not states["pinky"]
        )

    def recognize(self, hand: Hand) -> GestureType:
        """Trả loại cử chỉ phù hợp nhất với một bàn tay."""
        if self.is_pinch(hand):
            return GestureType.PINCH

        states = self.get_finger_states(hand)
        if self._all_fingers_extended(states):
            return GestureType.OPEN_PALM
        if self._all_fingers_folded(states):
            return GestureType.FIST
        open_finger_count = sum(states.values())
        # INDEX_UP chỉ hợp lệ khi ngón trỏ là ngón duy nhất đang mở.
        if states["index"] and open_finger_count == 1:
            return GestureType.INDEX_UP
        # Chỉ phân loại hai ngón khi đúng ngón trỏ và ngón giữa đang mở.
        if self._is_two_finger_pattern(states):
            return GestureType.TWO_FINGERS
        return GestureType.NONE
