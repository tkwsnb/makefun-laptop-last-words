from pathlib import Path

LAST_WORDS = "'Tell my charger I loved her,' whispered the laptop at 1%,"
FINAL_ACTION = "closing 47 tabs it swore it needed."
ENTRY_TEXT = " ".join((LAST_WORDS, FINAL_ACTION))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
