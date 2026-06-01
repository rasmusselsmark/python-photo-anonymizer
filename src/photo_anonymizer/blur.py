from pathlib import Path

from photo_anonymizer.detector import FaceBox


def blur_regions(
    image_path: Path,
    output_path: Path,
    regions: list[FaceBox],
    strength: int,
) -> None:
    raise NotImplementedError
