"""Late Line, Big Laugh — make.fun entry.

Writes one line (1-140 characters) to /output/entry.txt: the funniest
excuse for being late to work.

The line subverts the stock traffic excuse in the first clause
("the traffic was fine") and lands a self-aware twist: the lateness
was spent rehearsing the excuse itself. Short, punchy, fresh, and
the joke lands in the line itself, with no explanation needed.
Chosen over alarm, dog, and self-driving-car angles: those are the
crowded stock excuses, while rehearsing the excuse is a new angle
a boss could actually hear, deadpan, in one read.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late — the traffic was fine, I just needed 40 extra "
    "minutes to rehearse this excuse."
)


def main() -> None:
    # Gate: 1-140 characters, a single non-blank line of UTF-8 text.
    assert 1 <= len(EXCUSE) <= 140, len(EXCUSE)
    assert "\n" not in EXCUSE and EXCUSE.strip(), "must be one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")
    print(f"Wrote {len(EXCUSE)} characters to {out}")


if __name__ == "__main__":
    main()
