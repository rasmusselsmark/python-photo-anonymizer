from pathlib import Path
from typing import Annotated

import typer

from photo_anonymizer.anonymizer import anonymize_image

app = typer.Typer(help="Anonymize photos by detecting and blurring faces.")


@app.command()
def anonymize(
    input_path: Annotated[
        Path,
        typer.Argument(exists=True, readable=True, help="Input image or directory."),
    ],
    output_path: Annotated[
        Path,
        typer.Argument(help="Output image or directory."),
    ],
    blur_strength: Annotated[
        int,
        typer.Option("--blur", "-b", help="Gaussian blur kernel size."),
    ] = 25,
) -> None:
    """Detect faces in INPUT_PATH and write a blurred copy to OUTPUT_PATH."""
    anonymize_image(input_path, output_path, blur_strength=blur_strength)


if __name__ == "__main__":
    app()
