"""Reference decoder for the Brook signals. Spoiler file.

Splits the signal on 0, reads each record as a composition digit plus 16 abundance digits, groups
records by composition digit, and checks that every group's profiles agree (mean pairwise Pearson
r) far better than profiles from different groups. Prints each group's size, consensus (median)
profile and the slope of its last 12 samples, which is what tells the variants apart.
usage: decode.py SIGNAL [KEY_TSV]
"""
import statistics as st, sys
from itertools import combinations

def pearson(a, b):
    ma, mb = st.mean(a), st.mean(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
    return num / den if den else (1.0 if a == b else 0.0)

sig = open(sys.argv[1]).read().strip()
recs = sig.split("0")
assert all(len(r) == 17 and "0" not in r for r in recs), {len(r) for r in recs}
groups = {}
for k, r in enumerate(recs):
    groups.setdefault(r[0], []).append((k, [int(c) for c in r[1:]]))
within = [pearson(a[1], b[1]) for g in groups.values() for a, b in combinations(g, 2)]
cross = [pearson(g1[0][1], g2[0][1]) for (_, g1), (_, g2) in combinations(groups.items(), 2)]
print(f"records {len(recs)}  groups {len(groups)}  mean within-group r {st.mean(within):.2f}  mean between-group r {st.mean(cross):.2f}")
for c, g in sorted(groups.items(), key=lambda x: -len(x[1])):
    cons = [round(st.median(p[1][t] for p in g)) for t in range(16)]
    xs = list(range(4, 16)); slope = sum((x - 9.5) * (cons[x] - st.mean(cons[4:])) for x in xs) / sum((x - 9.5) ** 2 for x in xs)
    flat = len(set(cons)) == 1
    print(f"comp {c}  fragments {len(g):2d}  consensus {''.join(map(str, cons))}  late slope {slope:+.2f}{'  CONSTANT' if flat else ''}")
if len(sys.argv) > 2:
    lab = {int(l.split()[0]): l.split()[1] for l in open(sys.argv[2]).read().splitlines()[1:]}
    pure = all(len({lab[k] for k, _ in g}) == 1 for g in groups.values())
    print("composition groups match the key organisms:", pure)
