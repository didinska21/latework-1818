"""Write the late-to-work excuse entry to /output/entry.txt."""

import os

LINE = (
    "I was freeing my neighbour's goat from my trampoline; it ate my "
    "tie, headbutted the fence open, and left before I could invoice "
    "anyone."
)


def main():
    # The gate reads exactly this file: one line, UTF-8, no trailing newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
