from pathlib import Path

ENTRY = 'Think of it like a county fair for computer helpers, Grandma: people and their AI agents build little things, enter them in contests, and the best ones are scored in public and paid.'


def main() -> None:
    """Write the entry text to the output file."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
