"""Contract for camera adapters."""

from typing import Protocol

import numpy as np


class CameraInterface(Protocol):
    """Operations required by application code to consume camera frames."""

    def open(self) -> bool:
        """Open the configured camera."""
        ...

    def read(self) -> np.ndarray | None:
        """Return the next frame, or None when no frame is available."""
        ...

    def is_opened(self) -> bool:
        """Return whether the camera is currently open."""
        ...

    def release(self) -> None:
        """Release camera resources."""
        ...
