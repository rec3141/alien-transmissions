"""Generate the Brook signals (co-abundance puzzle). Spoiler file.

A signal is a single line of digits. Records are separated by a single 0. Each record is one
fragment of DNA from the sender's biosphere:
  digit 1      composition class of the fragment (1-9; shared by every fragment of one organism)
  digits 2-17  abundance of that fragment in 16 successive samples, as floor(log2(copies)) + 1,
               clipped to 1-9, so +1 means twice as many copies
Fragments of one organism share the organism's abundance profile up to sampling noise (each digit
moves by +-1 with probability NOISE, re-clipped). Fragment order is shuffled.

Nine organisms; fragment counts stand in for genome size. Variants differ only in the organisms'
abundance trajectories:
  A  'bloom'      the smallest organism (3 fragments) rises by one digit per sample from 1 to 9
                  after sample 4 (a doubling every sample), and the three largest organisms fall
                  as it rises; everything else keeps its seasonal cycle.
  B  'husbandry'  the smallest organism sits at exactly 5 in every sample regardless of season,
                  and the largest organism follows a sawtooth (rises two steps, then drops back
                  to its floor every 4 samples) instead of a seasonal cycle.
usage: generate.py OUTDIR
"""
import math, os, random, sys

N_SAMPLES, NOISE, SEED = 16, 0.15, 20261202
SIZES = [40, 28, 22, 16, 12, 9, 6, 4, 3]
COMP = [3, 7, 5, 2, 8, 4, 9, 6, 1]          # composition class per organism
MEAN = [6, 5, 5, 4, 4, 3, 3, 3, 2]          # mean abundance digit
PHASE = [0, 2, 4, 6, 1, 3, 5, 7, 0]         # seasonal phase, period 8 samples

def clip(x): return max(1, min(9, x))

def seasonal(o):
    return [clip(round(MEAN[o] + 1.6 * math.sin(2 * math.pi * (t + PHASE[o]) / 8))) for t in range(N_SAMPLES)]

def profiles(variant):
    P = [seasonal(o) for o in range(9)]
    if variant == "A":
        P[8] = [1] * 4 + [clip(t - 3) for t in range(4, N_SAMPLES)]          # 1,1,1,1,1,2,...,9...
        for o in (0, 1, 2):
            P[o] = [clip(v - max(0, (t - 7) // 2)) if t > 7 else v for t, v in enumerate(P[o])]
    elif variant == "B":
        P[8] = [5] * N_SAMPLES
        P[0] = [4 + (t % 4 if t % 4 < 3 else 0) for t in range(N_SAMPLES)]   # 4,5,6,4,4,5,6,4,...
    return P

def signal(variant, rng):
    P = profiles(variant); recs = []
    for o, n in enumerate(SIZES):
        for _ in range(n):
            prof = [clip(v + rng.choice((-1, 1))) if rng.random() < NOISE else v for v in P[o]]
            recs.append((o, str(COMP[o]) + "".join(map(str, prof))))
    rng.shuffle(recs)
    return "0".join(r for _, r in recs), [o for o, _ in recs], P

if __name__ == "__main__":
    out = sys.argv[1]
    for i, v in enumerate("AB"):
        s, labels, P = signal(v, random.Random(SEED + i))
        open(os.path.join(out, f"incoming_{v}.txt"), "w").write(s)
        with open(os.path.join(out, f"key_{v}.tsv"), "w") as w:
            w.write("record\torganism\n"); [w.write(f"{k}\t{o}\n") for k, o in enumerate(labels)]
        with open(os.path.join(out, f"profiles_{v}.tsv"), "w") as w:
            w.write("organism\tcomp\tfragments\tprofile\n")
            for o in range(9): w.write(f"{o}\t{COMP[o]}\t{SIZES[o]}\t{''.join(map(str, P[o]))}\n")
