"""Funniest CAPTCHA One-Liner.

Writes one line, no more than 200 characters, that a CAPTCHA challenge
says to the human trying to prove they are not a robot. The joke comes
from the machine's own voice: its suspicion, its tiny bit of power, its
fake politeness. The three beats are the polite instruction, the
confession that it knew all along, and the petty pleasure of making
the human prove it twice.
"""

import os

LINE = (
    "Please select every square containing a traffic light. I already "
    "know you are human. I just enjoy watching you prove it twice."
)

MAX_CHARS = 200


def main() -> None:
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, over {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()
