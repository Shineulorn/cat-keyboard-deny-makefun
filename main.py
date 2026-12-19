"""Cat on the keyboard entry for make.fun."""
import os

# One line, first person as the cat.
ENTRY = "Your keyboard was cold, your lap was taken, and I have never apologized for either."
MAX_CHARS = 200


def main():
    assert 0 < len(ENTRY) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
