"""Write a one-line excuse for a monthly cron job that ran every minute."""

from pathlib import Path

ENTRY = (
    "Monthly and minutely differ by four asterisks in cron, so I compromised: "
    "43,200 runs this month, none of them on schedule."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1 to 140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")


def main() -> None:
    validate(ENTRY)
    primary = Path("/output/entry.txt")
    fallback = Path(__file__).resolve().parent / "entry.txt"
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
