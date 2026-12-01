from pathlib import Path

OPENING = "Solana clears a whole city\u2019s payments in one blink"
MIDDLE = "each settled in 400 milliseconds"
ENDING = "for less than a penny, with no bank in between."


def build_line():
    dash = "\u2014"
    return f"{OPENING} {dash} {MIDDLE}, {ENDING}"


def emit():
    text = build_line()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry length out of range")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    emit()
