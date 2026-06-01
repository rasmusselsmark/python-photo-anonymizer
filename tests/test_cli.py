from typer.testing import CliRunner

from photo_anonymizer.cli import app

runner = CliRunner()


def test_help() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "Detect faces" in result.output
