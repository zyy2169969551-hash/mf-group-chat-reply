"""One ruling to end the group chat: next sender hosts and explains."""

import os

RULING = (
    "Official ruling: whoever sends the next message has to host, cook, "
    "and explain this entire argument to Grandma in person."
)
CHAR_CAP = 280
WORD_CAP = 25


def render() -> str:
    assert len(RULING) <= CHAR_CAP, f"{len(RULING)} chars over {CHAR_CAP}"
    assert len(RULING.split()) <= WORD_CAP, "ruling runs long"
    assert RULING.startswith("Official ruling:"), "keep the gavel"
    assert "Grandma" in RULING, "Grandma is the enforcement"
    return RULING


def main() -> None:
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render() + "\n")
    print(render())


if __name__ == "__main__":
    main()
