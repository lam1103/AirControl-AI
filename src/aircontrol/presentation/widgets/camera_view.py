"""Hiển thị frame camera cùng landmarks và trạng thái xử lý."""

import cv2
import numpy as np

from ...application.dto.frame_result import FrameResult

_HAND_CONNECTIONS = (
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (17, 18), (18, 19), (19, 20),
    (0, 17),
)


def render_camera_view(frame: np.ndarray, result: FrameResult) -> np.ndarray:
    """Tạo bản sao frame đã vẽ landmarks và trạng thái nhận diện."""
    view = frame.copy()
    height, width = view.shape[:2]

    for hand in result.hands:
        points = [
            (
                max(0, min(width - 1, round(landmark.x * (width - 1)))),
                max(0, min(height - 1, round(landmark.y * (height - 1)))),
            )
            for landmark in hand.landmarks
        ]
        for start, end in _HAND_CONNECTIONS:
            cv2.line(view, points[start], points[end], (0, 200, 0), 2)
        for point in points:
            cv2.circle(view, point, 4, (0, 0, 255), -1)

    status_lines = [
        (
            f"Theo doi: CO | so tay: {len(result.hands)}"
            if result.is_hand_detected
            else "Theo doi: KHONG | khong phat hien ban tay"
        )
    ]
    status_lines.extend(
        f"Tay {index}: {hand.handedness or 'Unknown'} | tin cay: {hand.confidence:.2f}"
        for index, hand in enumerate(result.hands, start=1)
    )
    status_lines.append(
        f"Gesture hien tai: {result.gesture.gesture_type.value} | "
        f"tin cay: {result.gesture.confidence:.2f}"
    )

    for line_number, text in enumerate(status_lines):
        cv2.putText(
            view,
            text,
            (10, 30 + line_number * 25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2,
        )
    return view
