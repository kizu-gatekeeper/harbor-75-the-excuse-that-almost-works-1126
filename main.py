"""Entry for make.fun: The Excuse That Almost Works.

Writes one hurried, almost-believable excuse text to entry.txt.

Kept to 20 words so it reads like a real text sent in a rush.
"""
import os

LINE = "Boss, boiler burst and flooded the flat, plumber can only come Thursday, I have to stay home for him, sorry"
MAX_CHARS = 140
MAX_WORDS = 20


def main():
    assert LINE.strip(), "entry must not be empty"
    assert "\n" not in LINE, "entry must be exactly one line"
    assert len(LINE) <= MAX_CHARS, "entry exceeds max chars"
    assert len(LINE.split()) <= MAX_WORDS, "entry exceeds max words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
