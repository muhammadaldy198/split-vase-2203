from pathlib import Path

SPLIT = [
    "We split it: you claim the $400 vase on insurance,",
    "I keep the sunny shelf,",
    "and neither of us tells the dog.",
]


def build_line():
    # Money first, territory second, silence last.
    return " ".join(fragment.strip() for fragment in SPLIT)


def publish():
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(build_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    publish()
