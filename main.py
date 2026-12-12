import os

EXCUSE = (
    "It works on my machine — I tested it as admin at noon with March's cache "
    "still warm; production met it at 3 a.m. as a guest, and it turns out the "
    "guest button was just decoration."
)


def main() -> None:
    """Write the one-line excuse to the entry output file."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
