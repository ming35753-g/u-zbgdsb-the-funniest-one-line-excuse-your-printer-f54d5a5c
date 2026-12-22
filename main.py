"""Write the printer's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, I waited for page 12, your signature line, blinked my orange "
    "light at your boss, then chewed that sheet into an accordion."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
