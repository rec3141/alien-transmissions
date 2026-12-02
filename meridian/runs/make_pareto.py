#!/usr/bin/env python3
"""Build pareto.html: cost/tokens vs score Pareto frontiers for Meridian signal A.

Panels
  1. Round 1 blind turn: cost of the first answer vs blind rubric score (/10).
  2. Round 2: session cost vs hint score (solved runs; unsolved shown on a strip).
  3. Round 2: session output tokens vs hint score.
GPT (Codex) runs have no token or cost data, so they can't be placed.
"""
import csv, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(HERE, *a)
FAM = {'haiku': 'Haiku', 'sonnet': 'Sonnet', 'opus': 'Opus', 'fable': 'Fable'}

# --- round 1: blind turn usage (turn 1 of each transcript) + blind score ---
r1 = []
blind = {}
for line in open(P('SCORECARD-round1.md')):
    c = [x.strip() for x in line.split('|')]
    if len(c) > 7 and re.fullmatch(r'\d\d', c[1]):
        blind[c[1]] = (c[2].split()[0].lower(), c[3], int(re.sub(r'\D', '', c[5])), re.sub(r'\*', '', c[6]))
for run, (fam, eff, score, reading) in blind.items():
    txt = open(P('transcripts', f'run_{run}.md')).read()
    t1 = txt.split('## Turn 1', 1)[1].split('## Turn 2', 1)[0]
    m = re.search(r'turn: outputTokens (\d+).*?costUSD ([0-9.]+)', t1)
    r1.append({'run': run, 'fam': FAM[fam], 'effort': eff, 'score': score,
               'cost': float(m.group(2)), 'tokens': int(m.group(1)), 'solved': score >= 5, 'note': reading})

# --- round 2: session totals + hint score + final status --------------------
use = {r['run']: r for r in csv.DictReader(open(P('round2', 'usage-final.csv')))}
r2 = []
for line in open(P('SCORECARD-round2.md')):
    c = [x.strip() for x in line.split('|')]
    if len(c) > 12 and re.fullmatch(r'R2-\d\d', c[1]):
        run = c[1]; u = use[run]
        r2.append({'run': run, 'fam': c[2].split()[0], 'effort': c[3], 'h': int(c[8]),
                   'score': int(c[9]), 'solved': c[10].startswith('✓'), 'note': c[10],
                   'cost': float(u['cost_usd']), 'tokens': int(u['output_tokens'])})

data = {'r1': r1, 'r2': r2}
tpl = open(P('pareto_template.html')).read()
open(P('pareto.html'), 'w').write(tpl.replace('__DATA__', json.dumps(data)))
print(len(r1), 'round-1 points,', len(r2), 'round-2 points')
