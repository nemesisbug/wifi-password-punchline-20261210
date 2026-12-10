from pathlib import Path

ENTRY = "I changed our Wi-Fi password to 'AskYourMother' — the kids now visit her every Sunday and call it tech support."


def main() -> None:
    text = ENTRY + "\n"
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
