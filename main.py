"""Write one unpopular truth to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Half of meetings exist so nobody has to be the one person "
    "who made the decision alone."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 200


def validate(line: str) -> str:
    """Return the output text after checking the one-sentence gate."""
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line != line.strip() or "  " in line:
        raise ValueError("entry must not have stray or doubled spaces")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be a single sentence ending in one period")
    if "!" in line or "?" in line:
        raise ValueError("entry must contain only one sentence")

    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise ValueError("entry must be 1 to 200 characters including newline")
    return text


def main() -> None:
    text = validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
