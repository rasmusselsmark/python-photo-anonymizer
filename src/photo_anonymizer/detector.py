from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class FaceBox:
    x: int
    y: int
    width: int
    height: int


def detect_faces(image_path: Path) -> list[FaceBox]:
    raise NotImplementedError
