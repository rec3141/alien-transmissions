#!/usr/bin/env python3
"""Build stage-progress.html: rung reached (x) vs cumulative output tokens and hint cost h (y).

Inputs: stage_progress.csv (Claude runs, all arms) and the GPT (Codex) ledgers.
"""
import csv, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(HERE, *a)
FAM = lambda m: next((f for f in ['Haiku', 'Sonnet', 'Opus', 'Fable'] if f.lower() in m.lower()), m)

runs = {}
for r in csv.DictReader(open(P('stage_progress.csv'))):
    k = r['run']
    d = runs.setdefault(k, {'run': k, 'arm': r['arm'], 'fam': FAM(r['model']), 'effort': r['effort'], 'pts': []})
    tok = r.get('cum_output_tokens') or ''
    d['pts'].append({'x': int(float(r['rung_reached'])), 'h': float(r['h']),
                     't': int(float(tok)) if tok.strip() else None, 'solved': r['solved_here'].strip() == '1'})

NAMES = {'gpt-6-luna': 'Luna', 'gpt-6.1-terra': 'Terra', 'gpt-6.2-sol': 'Sol', 'gpt-6.2-astra': 'Astra'}
for f in ['sol-astra-rerun-ledger.csv', 'terra-luna-ledger.csv']:
    for r in csv.DictReader(open(P(f))):
        k = f"{NAMES[r['model']]} {r['effort']}"
        d = runs.setdefault(k, {'run': k, 'arm': 'GPT ledgers', 'fam': NAMES[r['model']], 'effort': r['effort'],
                                'pts': [{'x': 0, 'h': 0, 't': None, 'solved': False}], 'rung': 0})
        st = r['stage']
        if re.fullmatch(r'S\d+', st):
            d['rung'] = max(d['rung'], int(st[1:]))
            d['pts'].append({'x': d['rung'], 'h': float(r['hints_received']), 't': None, 'solved': False})
        elif re.fullmatch(r'F\d+', st):
            d['pts'].append({'x': d['rung'], 'h': float(r['hints_received']), 't': None, 'solved': False})
for d in runs.values():
    if d['arm'] == 'GPT ledgers':
        d['pts'][-1]['solved'] = not (d['run'] == 'Luna high')  # Luna high ended partial (axes provisional)

out = open(P('stage_template.html')).read().replace('__DATA__', json.dumps(list(runs.values())))
open(P('stage-progress.html'), 'w').write(out)
print(len(runs), 'runs')
