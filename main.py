import os
from pathlib import Path

LINE = (
    "2 AM, fourth opening: he came for 'water,' and is now eating "
    "shredded cheese from the bag like a raccoon with Wi-Fi."
)


def main():
    assert 1 <= len(LINE) <= 180
    entry_out = os.environ.get("ENTRY_OUT")
    target = Path(entry_out) / "output" / "entry.txt" if entry_out else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
