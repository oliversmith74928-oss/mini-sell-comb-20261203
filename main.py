"""Sell a Comb to a Bald Man in One Line — make.fun text-Mini entry.

Writes a single original sales line (at most 199 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only; never writes
into the repository directory.
"""

import os

LINE = (
    "Only $2, sir \u2014 with zero hair to snag, this comb will never "
    "tangle, never pull, and it doubles as a back scratcher on weekends. "
    "Smooth scalp, smooth sailing."
)


def main() -> None:
    if not (1 <= len(LINE) <= 199) or not LINE.strip() or "\n" in LINE:
        raise ValueError("entry must be one line of 1-199 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
