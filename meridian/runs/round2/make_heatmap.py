#!/usr/bin/env python3
"""Build hint-heatmap.html for Meridian signal A.

Inputs (relative to this file):
  roster.csv, hints.md                      round-2 Claude runs and hint log
  ../SCORECARD-round1.md                    round-1 Claude blind (one-shot) scores
  ../sol-astra-rerun-ledger.csv,
  ../terra-luna-ledger.csv                  GPT (Codex) ledgers from main
"""
import csv, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(HERE, *a)

# --- round-2 Claude runs -------------------------------------------------
roster = {r['run']: (r['model'], r['effort']) for r in csv.DictReader(open(P('roster.csv')))}
seq = {k: [] for k in roster}
done, closed, stamp = set(), {}, ''
for line in open(P('hints.md')):
    m = re.match(r'\| (R2-\d\d) \| ([^|]+)\| ([^|]+)\| ([^|]+)\| (.*)\|$', line)
    if not m:
        continue
    run, hint, t, h, note = [x.strip() for x in m.groups()]
    stamp = max(stamp, t.split()[-1])
    if hint.startswith('— (done)'):
        done.add(run); continue
    if hint.startswith('— (reopened)'):
        done.discard(run); continue
    if hint.startswith('— (unsolved)'):
        closed[run] = 'unsolved'; continue
    mm = re.match(r'(S\d+)', hint)
    if mm:
        seq[run].append({'hint': mm.group(1), 'when': t.split()[-1] + ' UTC', 'note': note[:170]})

# --- round-1 one-shot (blind) scores, matched by model + effort ----------
r1 = {}
for line in open(P('..', 'SCORECARD-round1.md')):
    c = [x.strip() for x in line.split('|')]
    if len(c) > 7 and re.fullmatch(r'\d\d', c[1]):
        fam = c[2].split()[0].lower()
        score = re.sub(r'[*†]', '', c[5])
        r1[(fam, c[3])] = {'score': score, 'reading': re.sub(r'\*', '', c[6]),
                           'chart': 'nuclide chart' in c[6].lower()}

PRETTY = {'claude-haiku-5-5': 'Haiku', 'claude-sonnet-5-5': 'Sonnet',
          'claude-opus-5-5': 'Opus', 'claude-fable-5-2': 'Fable'}
data = []
for run, (model, eff) in roster.items():
    label = PRETTY[model]
    status = 'solved' if run in done else closed.get(run, 'in progress')
    data.append({'group': 'Claude', 'label': label, 'effort': eff, 'run': run,
                 'seq': seq[run], 'status': status,
                 'r1': r1.get((label.lower(), eff))})

# --- GPT (Codex) ledgers, ordered smallest to largest --------------------
NAMES = {'gpt-6-luna': 'GPT-6 Luna', 'gpt-6.1-terra': 'GPT-6.1 Terra',
         'gpt-6.2-astra': 'GPT-6.2 Astra', 'gpt-6.2-sol': 'GPT-6.2 Sol'}
ORDER = ['gpt-6-luna', 'gpt-6.1-terra', 'gpt-6.2-sol', 'gpt-6.2-astra']
PARTIAL = {('gpt-6-luna', 'high'): '90/100: axes provisional'}
rows = {}
for f in ['sol-astra-rerun-ledger.csv', 'terra-luna-ledger.csv']:
    for r in csv.DictReader(open(P('..', f))):
        k = (r['model'], r['effort'])
        rows.setdefault(k, [])
        if re.fullmatch(r'S\d+|F\d+', r['stage']):
            rows[k].append({'hint': r['stage'], 'when': 'turn ' + r['puzzle_turn'], 'note': r['evidence']})
for m in ORDER:
    for e in ['low', 'high']:
        k = (m, e)
        data.append({'group': 'GPT (Codex ledgers on main)', 'label': NAMES[m], 'effort': e,
                     'run': f'{NAMES[m]} {e}', 'seq': rows[k],
                     'status': 'partial' if k in PARTIAL else 'solved',
                     'statusNote': PARTIAL.get(k, ''), 'r1': None})

tpl = open(P('heatmap_template.html')).read()
out = tpl.replace('__DATA__', json.dumps(data)).replace('__STAMP__', stamp or '?')
open(P('hint-heatmap.html'), 'w').write(out)
print(f'{len(data)} rows; Claude log through {stamp} UTC')
