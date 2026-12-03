"""The Alarm Clock's Funniest Excuse.

Writes one line - the funniest one-line excuse an alarm clock gives for
letting its owner sleep in - to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 100 characters, not only
white space, a single line, and the excuse itself (first-person clock voice).
"""

import os

LINE = "I woke up on time. You didn't. I decided to wait: waking you up is above my pay grade."


def validate(text: str) -> str:
    """The gate: UTF-8 text of 1 to 100 characters, not only white space,
    a single line, and the excuse itself."""
    assert 1 <= len(text) <= 100, f"line must be 1-100 chars, got {len(text)}"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "line must be a single line"
    return text


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
