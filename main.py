"""Emit the Moon's one-line review of Earth to the configured output directory.

Reads ``line.txt`` relative to this script so execution is independent of the
current working directory, writes its exact bytes to ``entry.txt`` inside
``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``), and sets deterministic
``0644`` world-readable permissions using only the Python standard library.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set and non-empty, else ``/output``."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the repository's entry line verbatim to the output directory."""
    # Resolve line.txt relative to main.py rather than the working directory.
    source_line_path = Path(__file__).resolve().parent / "line.txt"

    # Ensure the target output directory exists before writing entry.txt.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy UTF-8 bytes verbatim and force mode 0644 regardless of umask.
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_line_path.read_bytes())
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
