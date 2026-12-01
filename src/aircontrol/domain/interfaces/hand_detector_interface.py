"""Contract for hand detector adapters."""

from typing import Protocol

import numpy as np

from ..models.hand import Hand


class HandDetectorInterface(Protocol):
    """Operations required to detect hands from camera frames."""

    def detect(self, frame: np.ndarray) -> list[Hand]:
        """Return detected hands represented by domain models."""
        ...

    def close(self) -> None:
        """Release resources used by the detector."""
        ...
