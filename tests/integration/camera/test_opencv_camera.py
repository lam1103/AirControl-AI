import unittest
from unittest import mock

import numpy as np

from src.aircontrol.infrastructure.camera import opencv_camera
from src.aircontrol.infrastructure.camera.opencv_camera import OpenCVCamera


class FakeVideoCapture:
    def __init__(
        self,
        opened: bool = True,
        read_result: tuple[bool, np.ndarray | None] | None = None,
    ) -> None:
        self.opened = opened
        self.read_result = (False, None) if read_result is None else read_result
        self.released = False
        self.properties = {}

    def isOpened(self) -> bool:
        return self.opened and not self.released

    def set(self, property_id: int, value: int) -> bool:
        self.properties[property_id] = value
        return True

    def read(self) -> tuple[bool, np.ndarray | None]:
        return self.read_result

    def release(self) -> None:
        self.released = True


class OpenCVCameraTests(unittest.TestCase):
    def test_open_uses_directshow_and_requests_resolution_on_windows(self) -> None:
        capture = FakeVideoCapture()
        camera = OpenCVCamera(camera_index=2, width=800, height=600)

        with (
            mock.patch.object(
                opencv_camera.platform, "system", return_value="Windows"
            ),
            mock.patch.object(
                opencv_camera.cv2, "VideoCapture", return_value=capture
            ) as video_capture,
        ):
            self.assertTrue(camera.open())

        video_capture.assert_called_once_with(2, opencv_camera.cv2.CAP_DSHOW)
        self.assertEqual(
            capture.properties,
            {
                opencv_camera.cv2.CAP_PROP_FRAME_WIDTH: 800,
                opencv_camera.cv2.CAP_PROP_FRAME_HEIGHT: 600,
            },
        )
        self.assertTrue(camera.is_opened())

    def test_open_uses_default_backend_outside_windows(self) -> None:
        capture = FakeVideoCapture()
        camera = OpenCVCamera(camera_index=1)

        with (
            mock.patch.object(
                opencv_camera.platform, "system", return_value="Linux"
            ),
            mock.patch.object(
                opencv_camera.cv2, "VideoCapture", return_value=capture
            ) as video_capture,
        ):
            self.assertTrue(camera.open())

        video_capture.assert_called_once_with(1)

    def test_failed_open_releases_capture_and_read_returns_none(self) -> None:
        capture = FakeVideoCapture(opened=False)
        camera = OpenCVCamera()

        with mock.patch.object(
            opencv_camera.cv2, "VideoCapture", return_value=capture
        ):
            self.assertFalse(camera.open())

        self.assertTrue(capture.released)
        self.assertFalse(camera.is_opened())
        self.assertIsNone(camera.read())

    def test_read_returns_frame_and_release_is_idempotent(self) -> None:
        frame = np.zeros((2, 3, 3), dtype=np.uint8)
        capture = FakeVideoCapture(read_result=(True, frame))
        camera = OpenCVCamera()

        with mock.patch.object(
            opencv_camera.cv2, "VideoCapture", return_value=capture
        ):
            self.assertTrue(camera.open())

        self.assertIs(camera.read(), frame)
        camera.release()
        camera.release()

        self.assertTrue(capture.released)
        self.assertFalse(camera.is_opened())
        self.assertIsNone(camera.read())

    def test_read_returns_none_when_capture_fails_to_read(self) -> None:
        capture = FakeVideoCapture(read_result=(False, None))
        camera = OpenCVCamera()

        with mock.patch.object(
            opencv_camera.cv2, "VideoCapture", return_value=capture
        ):
            self.assertTrue(camera.open())

        self.assertIsNone(camera.read())


if __name__ == "__main__":
    unittest.main()
