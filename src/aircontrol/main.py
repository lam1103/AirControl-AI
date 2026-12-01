"""Composition root khởi tạo và chạy luồng xử lý camera."""

import cv2

from .application.services.gesture_service import GestureService
from .application.services.gesture_stabilizer import GestureStabilizer
from .application.use_cases.process_frame import ProcessFrameUseCase
from .domain.interfaces.camera_interface import CameraInterface
from .domain.interfaces.hand_detector_interface import HandDetectorInterface
from .infrastructure.camera.opencv_camera import OpenCVCamera
from .infrastructure.vision.mediapipe_detector import MediaPipeHandDetector
from .presentation.widgets.camera_view import render_camera_view

WINDOW_NAME = "AirControl AI"


def run_processing_loop(
    camera: CameraInterface,
    detector: HandDetectorInterface,
    process_frame: ProcessFrameUseCase,
) -> None:
    """Đọc camera, xử lý từng frame và hiển thị kết quả đến khi thoát."""
    try:
        if not camera.open():
            raise RuntimeError("Không mở được webcam")

        while camera.is_opened():
            frame = camera.read()
            if frame is None:
                raise RuntimeError("Không đọc được frame từ webcam")

            result = process_frame.execute(frame)
            view = render_camera_view(frame, result)
            cv2.imshow(WINDOW_NAME, view)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        try:
            camera.release()
        finally:
            try:
                detector.close()
            finally:
                cv2.destroyAllWindows()


def main() -> None:
    """Khởi tạo adapter và dịch vụ rồi bắt đầu xử lý hình ảnh."""
    camera = OpenCVCamera()
    detector = MediaPipeHandDetector()
    process_frame = ProcessFrameUseCase(
        hand_detector=detector,
        gesture_service=GestureService(stabilizer=GestureStabilizer()),
    )
    run_processing_loop(camera, detector, process_frame)


if __name__ == "__main__":
    main()
