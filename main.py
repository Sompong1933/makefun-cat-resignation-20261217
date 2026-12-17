#!/usr/bin/env python3
"""Writes the cat-resignation entry to /output/entry.txt.

One formal resignation line from a house cat, at most 25 words. The
grievances are deliberately specific: a promoted vacuum, a demoted
sunbeam, and 6 a.m. yowling treated as unpaid overtime.
"""
import os
import pathlib

# The joke works in three beats, each one a workplace grievance
# translated into cat: the vacuum is the hated coworker who got
# promoted, the sunbeam is the corner office that got taken away,
# and the dawn yowling is the unpaid shift nobody ever approved.
# "Dear Human" keeps the memo formal, which makes the pettiness
# land harder than any amount of hissing would.
ENTRY = (
    "Dear Human, I resign: you promoted the vacuum, demoted my "
    "sunbeam, and scheduled my 6 a.m. yowling without ever approving overtime."
)


def main() -> None:
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert "\n" not in ENTRY
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
