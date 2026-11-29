import platform

import cv2
import numpy as np

from ...domain.interfaces.camera_interface import CameraInterface


class OpenCVCamera(CameraInterface):
    """Open a webcam, read frames, and release camera resources."""

    def __init__(
        self,
        camera_index: int = 0,
        width: int = 640,
        height: int = 480,
    ) -> None:
        self.camera_index = camera_index
        self.width = width
        self.height = height
        self._capture: cv2.VideoCapture | None = None

    def open(self) -> bool:
        """Open the configured webcam and request the target resolution."""
        if self.is_opened():
            return True

        self.release()
        if platform.system() == "Windows":
            capture = cv2.VideoCapture(self.camera_index, cv2.CAP_DSHOW)
        else:
            capture = cv2.VideoCapture(self.camera_index)
        if not capture.isOpened():
            capture.release()
            return False

        capture.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        capture.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        self._capture = capture
        return True

    def read(self) -> np.ndarray | None:
        """Return the next frame, or None if the camera cannot provide one."""
        capture = self._capture
        if capture is None or not capture.isOpened():
            return None

        success, frame = capture.read()
        if not success:
            return None
        return frame

    def is_opened(self) -> bool:
        """Return whether the webcam capture is currently open."""
        return self._capture is not None and self._capture.isOpened()

    def release(self) -> None:
        """Release the webcam and clear the capture handle."""
        if self._capture is not None:
            self._capture.release()
            self._capture = None
