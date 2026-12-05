"""Export the make.fun news-image-20261205 entry poster deterministically.

Reads the bundled 1024x1024 ``entry.png`` next to this script and writes its
exact bytes to ``entry.png`` inside ``$MAKEFUN_OUTPUT_DIR`` (defaulting to
``/output``), creating the output directory if necessary.
"""

import os
from pathlib import Path

ENTRY_FILENAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir() -> Path:
    """Return the target output directory from MAKEFUN_OUTPUT_DIR or /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(env_dir) if env_dir else Path(DEFAULT_OUTPUT_DIR)


def export_entry(output_dir: Path | None = None) -> Path:
    """Copy the bundled entry.png byte-for-byte into the target output directory."""
    source_path = Path(__file__).resolve().parent / ENTRY_FILENAME
    if not source_path.is_file():
        raise FileNotFoundError(f"Bundled image not found: {source_path}")

    target_dir = output_dir if output_dir is not None else resolve_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)

    target_path = target_dir / ENTRY_FILENAME
    image_bytes = source_path.read_bytes()
    target_path.write_bytes(image_bytes)
    return target_path


def main() -> None:
    """CLI entry point."""
    export_entry()


if __name__ == "__main__":
    main()

