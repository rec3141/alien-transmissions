#!/usr/bin/env python3
"""Reference decoder for a Lantern signal: decode.py SIGNAL

Reports, for each short record, which long records contain it as written and which contain its reverse
complement. The complement pairing is found from the signal: of the three ways to pair four letters, the
decoder keeps the one under which the most short records, reversed and swapped, occur in a long record.
"""
import sys

text = open(sys.argv[1]).read()
long_part, short_part = text.strip().split("\n\n")
longs, shorts = long_part.split("\n"), short_part.split("\n")
letters = sorted(set("".join(longs)))
assert len(letters) == 4, letters
a, b, c, d = letters
pairings = [{a: b, b: a, c: d, d: c}, {a: c, c: a, b: d, d: b}, {a: d, d: a, b: c, c: b}]


def rc(s, p): return "".join(p[x] for x in reversed(s))
def hits(s): return [i for i, L in enumerate(longs) if s in L]


best = max(pairings, key=lambda p: sum(bool(hits(rc(s, p))) for s in shorts))
print("letters", letters, "| lengths of long records", [len(L) for L in longs])
print("pairing with most reverse-complement hits:", "-".join(sorted({"".join(sorted(k + v)) for k, v in best.items()})))
for s in shorts:
    print(f"{len(s):3d}  as written in {hits(s)}  reverse complement in {hits(rc(s, best))}")
