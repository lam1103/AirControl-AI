"""MediaPipe hand detection adapter."""

import cv2
import mediapipe as mp
import numpy as np

from ...domain.interfaces.hand_detector_interface import HandDetectorInterface
from ...domain.models.hand import Hand, Landmark


class MediaPipeHandDetector(HandDetectorInterface):
    """Convert MediaPipe hand results into domain hand models."""

    def __init__(
        self,
        max_num_hands: int = 1,
        model_complexity: int = 0,
        min_detection_confidence: float = 0.7,
        min_tracking_confidence: float = 0.7,
    ) -> None:
        self._hands = mp.solutions.hands.Hands(
            static_image_mode=False,
            max_num_hands=max_num_hands,
            model_complexity=model_complexity,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
        )
        self._closed = False

    def detect(self, frame: np.ndarray) -> list[Hand]:
        """Detect hands in a BGR frame and return library-independent data."""
        if self._closed:
            raise RuntimeError("Hand detector is closed")
        if not isinstance(frame, np.ndarray):
            raise TypeError("frame must be a NumPy array")
        if frame.ndim != 3 or frame.shape[2] != 3:
            raise ValueError("frame must be a 3-channel BGR image")

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb_frame.flags.writeable = False
        results = self._hands.process(rgb_frame)
        detected_landmarks = results.multi_hand_landmarks or ()
        handedness_results = results.multi_handedness or ()

        hands = []
        for index, detected_hand in enumerate(detected_landmarks):
            landmarks = tuple(
                Landmark(
                    x=float(landmark.x),
                    y=float(landmark.y),
                    z=float(landmark.z),
                )
                for landmark in detected_hand.landmark
            )
            classification = None
            if index < len(handedness_results):
                classifications = handedness_results[index].classification
                if classifications:
                    classification = classifications[0]

            hands.append(
                Hand(
                    landmarks=landmarks,
                    handedness=(
                        classification.label if classification is not None else None
                    ),
                    confidence=(
                        float(classification.score)
                        if classification is not None
                        else 0.0
                    ),
                )
            )

        return hands

    def close(self) -> None:
        """Close the MediaPipe Hands graph once."""
        if not self._closed:
            self._hands.close()
            self._closed = True
