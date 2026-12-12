"""One-line Yelp review, spoken by the packet itself."""

from pathlib import Path

REVIEW = (
    "★☆☆☆☆ Third night running he boils me at 2:07am in yesterday's mug "
    "and whispers, 'last one, I swear.' Sir, I can see the other eleven "
    "of me in the grocery bag."
)


def main() -> None:
    out = Path("/output/entry.txt")
    if out.parent.is_dir():
        out.write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
