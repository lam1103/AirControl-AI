"""Domain representation of detected hands and landmarks."""

from dataclasses import dataclass
import math

HAND_LANDMARK_COUNT = 21


@dataclass(frozen=True)
class Landmark:
    """A normalized 3D hand landmark."""

    x: float
    y: float
    z: float


@dataclass(frozen=True)
class Hand:
    """A detected hand independent of the vision library."""

    landmarks: tuple[Landmark, ...]
    handedness: str | None
    confidence: float

    def __post_init__(self) -> None:
        if not isinstance(self.landmarks, tuple):
            raise TypeError("landmarks must be a tuple")
        if len(self.landmarks) != HAND_LANDMARK_COUNT:
            raise ValueError(
                f"A hand must have exactly {HAND_LANDMARK_COUNT} landmarks"
            )
        if not all(isinstance(landmark, Landmark) for landmark in self.landmarks):
            raise TypeError("landmarks must contain only Landmark values")
        if self.handedness not in (None, "Left", "Right"):
            raise ValueError("handedness must be 'Left', 'Right', or None")
        if not math.isfinite(self.confidence) or not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be a finite value between 0 and 1")
