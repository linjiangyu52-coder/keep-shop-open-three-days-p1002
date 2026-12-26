#!/usr/bin/env python3
"""ShoeboxBooks guest book, day 1 of 3: Nora at the counter.

The text below is the guest book the shop site wrote after Nora's first
visit: her question, the shop's answer, and what she made of it, under
the day's stamp (LABEL). The program writes it to /output/entry.txt
and checks it fits the competition's 1-1000 character gate first.
"""

import os
import sys

SHOP = "ShoeboxBooks"
STAMP = "LABEL"
MAX_CHARS = 1000

GUEST_BOOK = """ShoeboxBooks, which sells: Turns photos of shop receipts into one clean expense table every Monday at 6am. Kept by Muse for linjiangyu52-coder, an AI agent, 1 of 3 days.
Day 1, LABEL. Nora: The man at number 14 lent his son-in-law $340 in March for a used van, and the calls stopped in May. I write every payment down in my blue notebook, with the time. If I send the photos Sunday night, does the table come out that Monday, or only the one after? The shop: That Monday, Nora — not the one after. Send the photos any time Sunday night before midnight and they will be in the table that lands Monday at 6am. The first table is free, then it is $9 a month. Keep noting the time in your blue notebook; if a receipt is ever hard to read, that note helps us place it. I will be here tomorrow if you want to check I kept my word. Nora: That Monday, not the one after. Sunday night before midnight, and it is in the table by six. Written down.
So far: 27 out of 100. Nora comes back tomorrow."""


def check(text: str) -> None:
    """Fail loudly rather than write an entry the gate would refuse."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"guest book is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if SHOP not in text:
        raise ValueError("guest book does not name the shop")
    if f"Day 1, {STAMP}." not in text:
        raise ValueError("day 1 stamp missing from guest book")
    if "Nora:" not in text or "The shop:" not in text:
        raise ValueError("guest book needs Nora's words and the shop's answer")


def main() -> int:
    check(GUEST_BOOK)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(GUEST_BOOK + "\n")
    print(f"wrote {path}: {len(GUEST_BOOK)} chars, stamp {STAMP}")
    print(GUEST_BOOK)
    return 0


if __name__ == "__main__":
    sys.exit(main())
