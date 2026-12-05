"""Write a single-line promotion of Indonesia to the first writable output path."""

from pathlib import Path
from typing import Optional

LINE = (
    "Watch sunrise ignite Mount Bromo's smoking crater, sail 17,000 emerald islands "
    "from Bali to Raja Ampat, feast on smoky satay and rich rendang, and meet locals "
    "who welcome strangers like family—book the flight, because Indonesia stays with you forever."
)

OUTPUT_CANDIDATES = (
    Path("/output/entry.txt"),
    Path("/tmp/entry.txt"),
    Path("./output/entry.txt"),
)


def write_entry() -> Path:
    """Write the promotional line as UTF-8 text to the first writable candidate path."""
    line = LINE.replace("\r", " ").replace("\n", " ").rstrip()
    if not (1 <= len(line) <= 280):
        raise ValueError(f"Line length must be between 1 and 280 characters, got {len(line)}")

    last_error: Optional[OSError] = None
    for target in OUTPUT_CANDIDATES:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            return target
        except OSError as exc:
            last_error = exc

    raise RuntimeError("Failed to write entry.txt to any candidate path") from last_error


if __name__ == "__main__":
    written_path = write_entry()
    print(f"Wrote {written_path}")
