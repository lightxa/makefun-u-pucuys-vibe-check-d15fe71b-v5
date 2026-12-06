"""Vibe check entry: writes the judged one line text to /output/entry.txt."""

from pathlib import Path

TEXT = "My codebase gives off the vibe of a 3am deploy where the rollback plan is one line: 'pray, then blame the cache.'"


def main():
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        f.write(TEXT)
    if not 1 <= len(TEXT) <= 199:
        raise ValueError("entry text must be 1 to 199 characters")
    print(f"Wrote {len(TEXT)} characters to {output_path}")


if __name__ == "__main__":
    main()
