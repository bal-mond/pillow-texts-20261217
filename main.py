import os

# Midnight text from a pillow to the person sleeping on it.
ENTRY = "You flipped me to the cool side three times tonight — commitment issues noted."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
