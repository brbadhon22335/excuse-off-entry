from pathlib import Path

LINE = "I cleared the cache; 40,000 requests immediately queued at the database like it was the only open bakery."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
