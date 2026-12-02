#!/usr/bin/env python3
"""Recompute the scoring anchors quoted in README.md from the signals themselves.

    python3 anchors.py

Everything here uses only what a solver has: the decoded cells, plus standard tables of
lifetimes, isotope fractions and solar abundances (inputs/).  A cell c is read as
10^(c - 0.5) atoms, give or take half a decade."""
import csv, math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from decode import decode

HERE = Path(__file__).resolve().parent
SYM = ("n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr "
       "Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt "
       "Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn").split()
LIFE, FRACTION = {}, {}
for r in csv.DictReader(open(HERE / 'inputs' / 'nuclides.csv')):
    k = (int(r['Z']), int(r['N']))
    if r['mean_life_s']:
        LIFE[k] = float(r['mean_life_s'])
    if r['natural_fraction']:
        FRACTION[k] = float(r['natural_fraction'])
SOLAR = {int(r['Z']): float(r['atoms_per_silicon_atom']) for r in csv.DictReader(open(HERE / 'inputs' / 'solar_abundances.csv'))}

def nuclide(name):
    digits = ''.join(c for c in name if c.isdigit())
    z = SYM.index(name[len(digits):])
    return z, int(digits) - z

def atoms(cell):
    return 10 ** (cell - 0.5)

def report(letter):
    wire = (HERE.parent / 'signals' / f'{letter}.txt').read_text()
    grid = decode(wire)
    cells = {(z, n): c for n, row in enumerate(grid) for z, c in enumerate(row) if c}
    get = lambda name: cells.get(nuclide(name), 0)
    print(f'\n=== signal {letter} ===')
    print(f'structure: {len(wire)} digits = 2 x {len(grid[0])} x {len(grid)}; largest first digit of a pair {max(wire[0::2])}; '
          f'{len(cells)} cells in use; protons to {max(z for z, n in cells)}, neutrons to {max(n for z, n in cells)}')
    print('rows 0-2:', ' | '.join(' '.join(f'{c:02d}' for c in row[:5]) for row in grid[:3]))
    stable = [k for k in cells if LIFE.get(k) == math.inf]
    print(f'chart: {len(stable)} stable nuclides present; best cell in column 43: {max((c for (z, n), c in cells.items() if z == 43), default=0)}, '
          f'column 61: {max((c for (z, n), c in cells.items() if z == 61), default=0)}, neighbours 42/44: '
          f'{max(c for (z, n), c in cells.items() if z == 42)}/{max(c for (z, n), c in cells.items() if z == 44)}; '
          f'mass 5: {max((c for (z, n), c in cells.items() if z + n == 5), default=0)}, mass 8: {max((c for (z, n), c in cells.items() if z + n == 8), default=0)}')
    # stock against solar proportions
    pairs = [(math.log10(SOLAR[z] * FRACTION[z, n]), c) for (z, n), c in cells.items() if (z, n) in FRACTION and z in SOLAR and LIFE.get((z, n), 0) > 1e15]
    mx, my = sum(x for x, _ in pairs) / len(pairs), sum(y for _, y in pairs) / len(pairs)
    slope = sum((x - mx) * (y - my) for x, y in pairs) / sum((x - mx) ** 2 for x, _ in pairs)
    off = [(c - 0.5) - (x * 1.0 + (my - 0.5 - mx)) for x, c in pairs]
    print(f'stock: {len(pairs)} natural nuclides; cell against log10(solar abundance x isotope fraction): slope {slope:.3f}, '
          f'{sum(abs(o) > 1.0 for o in off)} more than a decade off the line; total atoms about 1e{math.log10(sum(atoms(c) for c in cells.values())):.1f}')
    # the uranium series: each member should sit at parent x (lifetime ratio)
    u = get('238U')
    print('uranium series, cell found / cell predicted from 238U and lifetimes:', ', '.join(
        f'{m} {get(m):02d}/{math.floor(u - 0.5 + math.log10(LIFE[nuclide(m)] / LIFE[nuclide("238U")])) + 1:02d}'
        for m in ('234U', '230Th', '226Ra', '222Rn', '210Pb', '210Po')))
    t = get('232Th')
    print('thorium series:', ', '.join(
        f'{m} {get(m):02d}/{math.floor(t - 0.5 + math.log10(LIFE[nuclide(m)] / LIFE[nuclide("232Th")])) + 1:02d}' for m in ('228Ra', '228Th', '224Ra')))
    # what must be remade: nuclides that neither the stock, nor its decay series, nor fission can supply
    made = {k: c for k, c in cells.items() if LIFE.get(k, 1) < 3e7 and (k[1] < 1.15 * k[0] + 2 or k[0] + k[1] < 60) and k[0] > 0 and k[0] + k[1] > 4}
    floor = sum(10 ** (c - 1) / LIFE[k] for k, c in made.items() if k in LIFE)
    best = sum(atoms(c) / LIFE[k] for k, c in made.items() if k in LIFE)
    print(f'activity that only a beam explains ({len(made)} neutron-poor or light nuclides living under a year): at least 1e{math.log10(floor):.1f} '
          f'atoms remade per second, central 1e{math.log10(best):.1f}' if made else 'activity that only a beam explains: none')
    for name in ('11C', '7Be', '22Na', '54Mn', '18F'):
        if get(name):
            print(f'   {name}: cell {get(name):02d}, about 1e{get(name) - 0.5 - math.log10(LIFE[nuclide(name)]):.1f} made per second')
    if get('7Be') and get('10Be'):
        clock = atoms(get('10Be')) / (0.35 * atoms(get('7Be')) / LIFE[nuclide('7Be')])
        print(f'clock: 10Be cell {get("10Be")}, 7Be cell {get("7Be")}; at a production ratio of 0.35 the beam has run about {clock / 3.156e7:.0f} years (true lifetime of 10Be would give {LIFE[nuclide("10Be")] / 3.156e7:.2g})')
    if get('26Al') and get('22Na'):
        print(f'       26Al cell {get("26Al")}, 22Na cell {get("22Na")}; 14C cell {get("14C")} against 14N cell {get("14N")}')
    print('neutron dose: ' + ', '.join(f'{m} {get(m):02d}' for m in ('157Gd', '158Gd', '155Gd', '149Sm', '113Cd', '112Cd', '164Dy', '163Dy', '199Hg', '198Hg', '10B', '11B', '9Be', '6Li')))
    above = {}
    for (z, n), c in cells.items():
        if z > 92:
            above[z] = max(above.get(z, 0), c)
    print('above uranium, best cell per element:', ' '.join(f'{z}:{c:02d}' for z, c in sorted(above.items())) or 'nothing')
    print(f'cells below uranium with more than 146 neutrons: {sum(1 for (z, n) in cells if z < 92 and n > 146)}; nuclides not in the 2020 evaluation: {sum(1 for k in cells if k not in LIFE)}')
    return cells

if __name__ == '__main__':
    got = {s: report(s) for s in 'ABC'}
    print('\n=== between signals ===')
    for a, b in (('A', 'C'), ('B', 'C'), ('B', 'A')):
        both = set(got[a]) & set(got[b])
        print(f'{a} against {b}: {len(set(got[a]) - set(got[b]))} cells only in {a}, {len(set(got[b]) - set(got[a]))} only in {b}, {sum(got[a][k] != got[b][k] for k in both)} of {len(both)} shared cells differ')
