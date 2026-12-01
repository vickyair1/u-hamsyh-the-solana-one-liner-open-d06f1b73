import os

ENTRY = "Solana clears a whole city\u2019s payments in one blink \u2014 each settled in 400 milliseconds, for less than a penny, with no bank in between."


def main():
    line = ENTRY
    assert 1 <= len(line) <= 200, "entry must be 1-200 chars"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
