# python-photo-anonymizer

A Python command-line tool that anonymizes photos by detecting faces and blurring them.

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) for environment and dependency management

## Setup

```bash
uv sync
```

This creates a `.venv/` and installs runtime + dev dependencies from `pyproject.toml` / `uv.lock`.

## Usage

```bash
uv run photo-anonymizer INPUT_PATH OUTPUT_PATH [--blur 25]
```

Or via the module:

```bash
uv run python -m photo_anonymizer INPUT_PATH OUTPUT_PATH
```

See all options:

```bash
uv run photo-anonymizer --help
```

## Development

```bash
uv run pytest         # run tests
uv run ruff check .   # lint
uv run ruff format .  # format
```

## Project layout

```
src/photo_anonymizer/
  cli.py          # Typer CLI entry point
  anonymizer.py   # orchestrates detect → blur
  detector.py     # face detection
  blur.py         # region blurring
tests/            # pytest suite
```
