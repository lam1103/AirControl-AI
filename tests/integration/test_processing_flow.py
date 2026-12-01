import unittest
from unittest import mock

import numpy as np

from src.aircontrol.application.dto.frame_result import FrameResult
from src.aircontrol.domain.interfaces.camera_interface import CameraInterface
from src.aircontrol.domain.interfaces.hand_detector_interface import (
    HandDetectorInterface,
)
from src.aircontrol.domain.models.gesture import Gesture, GestureType
from src.aircontrol.main import WINDOW_NAME, run_processing_loop
from src.aircontrol.presentation.widgets.camera_view import render_camera_view


class ProcessingFlowTests(unittest.TestCase):
    def test_loop_reads_processes_displays_and_releases_resources(self) -> None:
        frame = np.zeros((4, 6, 3), dtype=np.uint8)
        camera = mock.Mock(spec=CameraInterface)
        camera.open.return_value = True
        camera.is_opened.side_effect = [True, False]
        camera.read.return_value = frame
        detector = mock.Mock(spec=HandDetectorInterface)
        process_frame = mock.Mock()
        result = FrameResult(
            hands=[],
            gesture=Gesture(GestureType.NONE, 0.0, 1.0),
            is_hand_detected=False,
        )
        process_frame.execute.return_value = result

        with (
            mock.patch("src.aircontrol.main.render_camera_view", return_value=frame),
            mock.patch("src.aircontrol.main.cv2.imshow") as show,
            mock.patch("src.aircontrol.main.cv2.waitKey", return_value=ord("q")),
            mock.patch("src.aircontrol.main.cv2.destroyAllWindows") as destroy,
        ):
            run_processing_loop(camera, detector, process_frame)

        camera.open.assert_called_once_with()
        camera.read.assert_called_once_with()
        process_frame.execute.assert_called_once_with(frame)
        show.assert_called_once_with(WINDOW_NAME, frame)
        camera.release.assert_called_once_with()
        detector.close.assert_called_once_with()
        destroy.assert_called_once_with()

    def test_failed_frame_read_still_releases_camera_and_detector(self) -> None:
        camera = mock.Mock(spec=CameraInterface)
        camera.open.return_value = True
        camera.is_opened.return_value = True
        camera.read.return_value = None
        detector = mock.Mock(spec=HandDetectorInterface)

        with (
            mock.patch("src.aircontrol.main.cv2.destroyAllWindows"),
            self.assertRaisesRegex(RuntimeError, "Không đọc được frame"),
        ):
            run_processing_loop(camera, detector, mock.Mock())

        camera.release.assert_called_once_with()
        detector.close.assert_called_once_with()

    def test_renderer_draws_on_a_copy_and_returns_the_annotated_frame(self) -> None:
        frame = np.zeros((8, 10, 3), dtype=np.uint8)
        result = FrameResult(
            hands=[],
            gesture=Gesture(GestureType.NONE, 0.0, 1.0),
            is_hand_detected=False,
        )

        view = render_camera_view(frame, result)

        self.assertIsNot(view, frame)
        self.assertEqual(view.shape, frame.shape)
        np.testing.assert_array_equal(frame, np.zeros_like(frame))

    def test_renderer_shows_tracking_metadata_and_all_landmark_points(self) -> None:
        frame = np.zeros((100, 100, 3), dtype=np.uint8)
        landmarks = [
            mock.Mock(x=index / 20, y=index / 20, z=0.0)
            for index in range(21)
        ]
        hand = mock.Mock(
            landmarks=landmarks,
            handedness="Right",
            confidence=0.96,
        )
        result = FrameResult(
            hands=[hand],
            gesture=Gesture(GestureType.INDEX_UP, 0.87, 1.0),
            is_hand_detected=True,
        )

        with (
            mock.patch(
                "src.aircontrol.presentation.widgets.camera_view.cv2.line"
            ) as draw_line,
            mock.patch(
                "src.aircontrol.presentation.widgets.camera_view.cv2.circle"
            ) as draw_circle,
            mock.patch(
                "src.aircontrol.presentation.widgets.camera_view.cv2.putText"
            ) as draw_text,
        ):
            render_camera_view(frame, result)

        self.assertEqual(draw_circle.call_count, 21)
        self.assertEqual(draw_line.call_count, 21)
        displayed_text = [call.args[1] for call in draw_text.call_args_list]
        self.assertEqual(
            displayed_text,
            [
                "Theo doi: CO | so tay: 1",
                "Tay 1: Right | tin cay: 0.96",
                "Gesture hien tai: INDEX_UP | tin cay: 0.87",
            ],
        )


if __name__ == "__main__":
    unittest.main()
