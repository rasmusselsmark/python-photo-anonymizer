from pathlib import Path

from photo_anonymizer.blur import blur_regions
from photo_anonymizer.detector import detect_faces


def anonymize_image(input_path: Path, output_path: Path, blur_strength: int = 25) -> None:
    faces = detect_faces(input_path)
    blur_regions(input_path, output_path, faces, strength=blur_strength)
