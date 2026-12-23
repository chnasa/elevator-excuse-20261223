"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

Writes the elevator's one-line excuse to /output/entry.txt.
The line is told in the elevator's own first-person voice: its load cell
counts nine passengers, its mirror counts eight, and it refuses to keep
carrying the extra one who never presses a button.
"""

from pathlib import Path

EXCUSE = (
    "I stopped between 4 and 5: my load cell says nine passengers, "
    "my mirror says eight, and I am done carrying the one who never "
    "presses a button."
)


def check(line: str) -> None:
    """Gate check: one clean line, 1-160 characters, no wrapping quotes."""
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    assert not (line.startswith('"') and line.endswith('"'))


def main() -> None:
    check(EXCUSE)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # A stale entry.txt may be read-only; remove it before writing fresh.
    if target.exists():
        target.chmod(0o644)
        target.unlink()
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
