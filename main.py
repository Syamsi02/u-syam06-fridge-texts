"""The Fridge Texts at 3AM: one dry, needy, observant line."""

import os

# The fridge has watched this ritual before: open, stare, close,
# open again as if the contents might have changed. They have not.
# The leftover rice has seniority now, and opinions.
LINE = (
    "3:04am. You opened me, stared, closed me, opened me again "
    "like I'd restocked. I haven't. The leftover rice is judging "
    "you too, and it's from Tuesday."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert LINE.strip()
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
