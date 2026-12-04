#!/usr/bin/env python3
"""Generate the Lantern signals from six small-subunit rRNA gene sequences.

usage: generate.py LTPLUS_FASTA OUTDIR
  LTPLUS_FASTA is ltplus_10_2026_compressed.fasta from the LTPlus July 2026 release (sequence in blocks of ten).
Writes OUTDIR/signals/incoming_{A,B,C}.txt and OUTDIR/spoilers/key.json.

A signal is six long records, a blank line, then short records, one record per line, in a four-letter alphabet.
The long records are the same in every variant. The short records are what the sender chose to say:
  A  every segment of nine or more bases that all six long records share, as written in them
  B  the reverse complements of those segments
  C  reverse complements of segments that the three bacterial records share and no archaeal record contains
"""
import hashlib, json, os, sys

IDS = ["Esch5268", "MadJanna", "BclS4531", "HbtSalin", "TtgMarit", "SflAcido"]   # the order of the long records
BACTERIA = ["Esch5268", "BclS4531", "TtgMarit"]; ARCHAEA = ["MadJanna", "HbtSalin", "SflAcido"]
GLYPH = {"A": "Y", "C": "W", "G": "Z", "U": "X"}                                  # the signal's alphabet
COMP = {"A": "U", "U": "A", "G": "C", "C": "G"}


def read(path):
    seq, cur = {}, None
    with open(path) as f:
        for l in f:
            if l[0] == ">":
                cur = l[1:].split()[0]; cur = cur if cur in IDS else None
                if cur: seq[cur] = []
            elif cur: seq[cur].append(l.strip().replace(" ", ""))
    seq = {k: "".join(v).upper().replace("T", "U") for k, v in seq.items()}
    for k in IDS:
        assert set(seq[k]) <= set("ACGU"), k
    return seq


def shared(seq, group, minlen, maxlen=60):
    """maximal segments of group[0] that occur in every member, longest first, none inside another"""
    a, out = seq[group[0]], []
    for L in range(maxlen, minlen - 1, -1):
        for i in range(len(a) - L + 1):
            s = a[i:i + L]
            if all(s in seq[g] for g in group[1:]) and not any(s in o for o in out): out.append(s)
    return sorted(out, key=a.index)


def rc(s): return "".join(COMP[c] for c in reversed(s))
def enc(s): return "".join(GLYPH[c] for c in s)


def main():
    fasta, out = sys.argv[1:3]
    seq = read(fasta)
    core = shared(seq, IDS, 9)
    bact = [s for s in shared(seq, BACTERIA, 14) if not any(s in seq[g] for g in ARCHAEA)]
    keep = []                                   # bacterial segments that do not overlap one already kept
    for s in sorted(bact, key=len, reverse=True):
        i = seq[BACTERIA[0]].index(s)
        if all(i + len(s) <= j or j + len(t) <= i for t in keep for j in [seq[BACTERIA[0]].index(t)]): keep.append(s)
    bact = sorted(keep, key=seq[BACTERIA[0]].index)
    short = {"A": core, "B": [rc(s) for s in core], "C": [rc(s) for s in bact]}
    os.makedirs(f"{out}/signals", exist_ok=True); os.makedirs(f"{out}/spoilers", exist_ok=True)
    key = {"long_records": IDS, "glyph": GLYPH, "core_segments": core, "bacterial_segments": bact, "signals": {}}
    for v, recs in short.items():
        text = "\n".join(enc(seq[k]) for k in IDS) + "\n\n" + "\n".join(enc(s) for s in recs) + "\n"
        with open(f"{out}/signals/incoming_{v}.txt", "w") as f: f.write(text)
        key["signals"][v] = {"sha256": hashlib.sha256(text.encode()).hexdigest(), "short_records": recs}
    key["lengths"] = {k: len(seq[k]) for k in IDS}
    with open(f"{out}/spoilers/key.json", "w") as f: json.dump(key, f, indent=1)
    print(json.dumps({"core": core, "bacterial": bact, "lengths": key["lengths"]}, indent=1))


main()
