import unittest
from types import SimpleNamespace
from unittest import mock

import numpy as np

from src.aircontrol.domain.models.hand import Hand, Landmark
from src.aircontrol.infrastructure.vision import mediapipe_detector
from src.aircontrol.infrastructure.vision.mediapipe_detector import (
    MediaPipeHandDetector,
)


class MediaPipeHandDetectorTests(unittest.TestCase):
    def create_detector(self):
        hands_graph = mock.Mock()
        with mock.patch.object(
            mediapipe_detector.mp.solutions.hands,
            "Hands",
            return_value=hands_graph,
        ) as hands_factory:
            detector = MediaPipeHandDetector()

        hands_factory.assert_called_once_with(
            static_image_mode=False,
            max_num_hands=1,
            model_complexity=0,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7,
        )
        return detector, hands_graph

    def test_detect_converts_bgr_frame_and_returns_domain_hand(self) -> None:
        detector, hands_graph = self.create_detector()
        landmarks = [
            SimpleNamespace(x=index / 20, y=index / 40, z=-index / 100)
            for index in range(21)
        ]
        hands_graph.process.return_value = SimpleNamespace(
            multi_hand_landmarks=[SimpleNamespace(landmark=landmarks)],
            multi_handedness=[
                SimpleNamespace(
                    classification=[SimpleNamespace(label="Left", score=0.95)]
                )
            ],
        )
        frame = np.full((2, 3, 3), (10, 20, 30), dtype=np.uint8)

        detected_hands = detector.detect(frame)

        self.assertEqual(len(detected_hands), 1)
        self.assertIsInstance(detected_hands[0], Hand)
        self.assertEqual(len(detected_hands[0].landmarks), 21)
        self.assertEqual(
            detected_hands[0].landmarks,
            tuple(
                Landmark(index / 20, index / 40, -index / 100)
                for index in range(21)
            ),
        )
        self.assertEqual(detected_hands[0].handedness, "Left")
        self.assertEqual(detected_hands[0].confidence, 0.95)

        processed_frame = hands_graph.process.call_args.args[0]
        np.testing.assert_array_equal(processed_frame[0, 0], (30, 20, 10))
        self.assertFalse(processed_frame.flags.writeable)
        np.testing.assert_array_equal(frame[0, 0], (10, 20, 30))

        detector.close()
        hands_graph.close.assert_called_once_with()

    def test_detect_returns_empty_list_when_no_hand_is_found(self) -> None:
        detector, hands_graph = self.create_detector()
        hands_graph.process.return_value = SimpleNamespace(
            multi_hand_landmarks=None,
            multi_handedness=None,
        )

        self.assertEqual(detector.detect(np.zeros((2, 2, 3), dtype=np.uint8)), [])
        detector.close()

    def test_missing_handedness_has_explicit_empty_metadata(self) -> None:
        detector, hands_graph = self.create_detector()
        landmarks = [
            SimpleNamespace(x=0.5, y=0.5, z=0.0)
            for _ in range(21)
        ]
        hands_graph.process.return_value = SimpleNamespace(
            multi_hand_landmarks=[SimpleNamespace(landmark=landmarks)],
            multi_handedness=None,
        )

        hand = detector.detect(np.zeros((2, 2, 3), dtype=np.uint8))[0]

        self.assertIsNone(hand.handedness)
        self.assertEqual(hand.confidence, 0.0)
        detector.close()

    def test_rejects_incomplete_landmark_result(self) -> None:
        detector, hands_graph = self.create_detector()
        landmarks = [
            SimpleNamespace(x=0.5, y=0.5, z=0.0)
            for _ in range(20)
        ]
        hands_graph.process.return_value = SimpleNamespace(
            multi_hand_landmarks=[SimpleNamespace(landmark=landmarks)],
            multi_handedness=None,
        )

        with self.assertRaisesRegex(ValueError, "exactly 21 landmarks"):
            detector.detect(np.zeros((2, 2, 3), dtype=np.uint8))

        detector.close()

    def test_rejects_non_bgr_frame_and_use_after_close(self) -> None:
        detector, hands_graph = self.create_detector()
        grayscale_frame = np.zeros((2, 2), dtype=np.uint8)
        with self.assertRaisesRegex(ValueError, "3-channel BGR"):
            detector.detect(grayscale_frame)

        detector.close()
        detector.close()
        hands_graph.close.assert_called_once_with()
        with self.assertRaisesRegex(RuntimeError, "closed"):
            detector.detect(np.zeros((2, 2, 3), dtype=np.uint8))


if __name__ == "__main__":
    unittest.main()
