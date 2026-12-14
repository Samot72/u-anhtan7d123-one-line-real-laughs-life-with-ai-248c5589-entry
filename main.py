"""Late, But Academically — one line about life with an AI assistant."""

import os

LINE = (
    "I asked my AI assistant for a quick excuse for being late; "
    "it gave me three options with citations, so now I'm late but academically."
)


def main() -> None:
    # Competition gate: one UTF-8 line, 1-140 characters.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
