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


if __name__ == "__main__":
    main()
