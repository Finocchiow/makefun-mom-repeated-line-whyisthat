"""Your Mom's Most Repeated Line entry.

One line, at most 200 characters, written to /output/entry.txt
when that folder exists, otherwise to a local output/ folder.
The ritual never changes: soup first, feelings second,
whether the wound is a scraped knee or a promotion.
"""

import os

LINE = (
    "'Eat first, then tell me what's wrong,' Mom says, already "
    "ladling soup: at 8 for a scraped knee, at 28 for a breakup, "
    "last Sunday for my promotion."
)


def validate(text):
    assert text.strip() == text
    assert "\n" not in text
    assert 1 <= len(text) <= 200
    return text


def target_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    line = validate(LINE)
    with open(target_path(), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
