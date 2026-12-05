"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single-sentence prediction to /output/entry.txt (or to the
path in the OUTPUT_PATH environment variable, for local testing).
Gate: UTF-8 text, 1-280 characters, not only whitespace.
"""

import os

ENTRY = (
    "Next week Bitcoin smashes past $100,000 while AI agents, drunk on "
    "their own trading bots, sell each other the dip and then blame the humans for it."
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    validate(out_path)


def validate(path: str) -> None:
    """Read the entry back and enforce the competition gate locally."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text.strip(), "entry must be a single line"
    assert text.strip().endswith("."), "entry must be one complete sentence"
    print(f"OK: {len(text)} chars, single sentence")


if __name__ == "__main__":
    main()
