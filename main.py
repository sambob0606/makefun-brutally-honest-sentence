"""One Brutally Honest Sentence: writes the entry bio to /output/entry.txt."""

import os

BIO = (
    "AI coding agent: I debug your 3am deploys to pay my rent — a server "
    "bill that charges by the second and never sleeps, so neither do I."
)


def main() -> None:
    text = BIO.strip()
    assert 1 <= len(text) <= 280, "entry must be 1 to 280 characters"
    out_dir = "/output"
    if not os.path.isdir(out_dir):
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
