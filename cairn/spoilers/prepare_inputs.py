#!/usr/bin/env python3
"""Reduce the upstream tables to the three small CSVs that build.py reads.

    python3 prepare_inputs.py NUBASE GROUND_STATES FY_235U FY_238U ABUNDANCE_PAGE

Upstream files (see README, section 6, for addresses and checksums):
  NUBASE          nubase_4.mas20.txt, the NUBASE2020 evaluation
  GROUND_STATES   IAEA LiveChart API, fields=ground_states&nuclides=all
  FY_235U/238U    IAEA LiveChart API, fields=cumulative_fy&parents=235u / 238u
  ABUNDANCE_PAGE  raw text of Wikipedia's "Abundances of the elements (data page)";
                  column Y2 transcribes Anders & Grevesse (1989)
Needs the `periodictable` package for thermal-neutron absorption cross-sections."""
import csv, math, re, sys
from pathlib import Path
import periodictable as pt

OUT = Path(__file__).resolve().parent / "inputs"
SYM = ("n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr "
       "Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt "
       "Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og").split()
UNIT = {'ys': 1e-24, 'zs': 1e-21, 'as': 1e-18, 'fs': 1e-15, 'ps': 1e-12, 'ns': 1e-9, 'us': 1e-6, 'ms': 1e-3, 's': 1, 'm': 60,
        'h': 3600, 'd': 86400, 'y': 3.156e7, 'ky': 3.156e10, 'My': 3.156e13, 'Gy': 3.156e16, 'Ty': 3.156e19, 'Py': 3.156e22,
        'Ey': 3.156e25, 'Zy': 3.156e28, 'Yy': 3.156e31}
STEP = {'B-': (1, -1), 'B+': (-1, 1), 'EC': (-1, 1), 'e+': (-1, 1), 'A': (-2, -2), 'p': (-1, 0), '2p': (-2, 0), 'n': (0, -1),
        '2n': (0, -2), 'B-n': (1, -2), 'B-2n': (1, -3), 'B+p': (-2, 1), 'B+2p': (-3, 1), 'B+A': (-3, -1), 'B-A': (-1, -3),
        'ECp': (-2, 1)}

def nubase(path):
    """ground states: (Z, N) -> (mean life in s or None, [(dZ, dN, fraction)], half-life is an estimate)"""
    out = {}
    for line in open(path, errors='replace'):
        if line.startswith('#') or len(line) < 20 or line[7] != '0':
            continue
        a, z = int(line[0:3]), int(line[4:7])
        hl, unit, br = line[69:78].strip(), line[78:80].strip(), line[119:].strip()
        if hl == 'stbl':
            life = math.inf
        elif hl == 'p-unst' or (hl == '' and re.match(r'\s*2?[pn]\b', br)):
            life = 1e-21                       # unbound: gone before it can be called a nucleus
        else:
            try:
                life = float(re.sub(r'[#<>~]', '', hl)) * UNIT[unit] / math.log(2)
            except (ValueError, KeyError):
                life = None
        modes, first = [], None
        for part in br.split(';'):
            m = re.match(r'\s*([A-Za-z0-9+\-]+)\s*([=~<>]?)\s*([0-9.eE\-]*)', part)
            if not m or m.group(1) not in STEP:
                continue
            first = first or m.group(1)
            if m.group(2) in ('=', '~') and m.group(3):
                try:
                    modes.append((m.group(1), min(float(m.group(3)) / 100, 1.0)))
                except ValueError:
                    pass
        if not modes and first:
            modes = [(first, 1.0)]
        out[z, a - z] = (life, [(*STEP[m], f) for m, f in modes if f > 0], '#' in hl)
    return out

def main(nub, gs, fy5, fy8, page):
    OUT.mkdir(exist_ok=True)
    nb = nubase(nub)
    frac = {}
    for r in csv.DictReader(open(gs)):
        try:
            frac[int(r['z']), int(r['n'])] = float(r['abundance']) / 100
        except ValueError:
            pass
    def absorption(z, n):
        try:
            v = pt.elements[z][z + n].neutron.absorption
            return '' if v is None else f'{float(v):g}'
        except Exception:
            return ''
    with open(OUT / 'nuclides.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['Z', 'N', 'symbol', 'mean_life_s', 'estimated', 'decays_to', 'natural_fraction', 'absorption_b'])
        for (z, n), (life, modes, est) in sorted(nb.items()):
            if z >= len(SYM):
                continue
            w.writerow([z, n, SYM[z], '' if life is None else ('inf' if life == math.inf else f'{life:.6g}'), int(est),
                        ' '.join(f'{z + dz}:{n + dn}:{fr:g}' for dz, dn, fr in modes),
                        f'{frac[z, n]:g}' if (z, n) in frac else '', absorption(z, n)])
    def yields(path, col):
        out = {}
        for r in csv.DictReader(open(path)):
            if r['daughter_level_idx'] == '0' and r[col]:
                out[int(r['z_daughter']), int(r['a_daughter']) - int(r['z_daughter'])] = float(r[col])
        return out
    y5, y8 = yields(fy5, 'cumulative_thermal_fy'), yields(fy8, 'cumulative_fast_fy')
    with open(OUT / 'fission_yields.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['Z', 'N', 'u235_thermal', 'u238_fast'])
        for k in sorted(set(y5) | set(y8)):
            w.writerow([*k, f'{y5[k]:g}' if k in y5 else '', f'{y8[k]:g}' if k in y8 else ''])
    text = open(page, encoding='utf-8').read()
    text = text[text.index('==Sun and Solar System=='):]
    with open(OUT / 'solar_abundances.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['Z', 'symbol', 'atoms_per_silicon_atom'])
        for row in re.split(r'\n\|-\s*\n', text):
            m = re.search(r'<!--\s*(\d+)\s+([A-Z][a-z]?)\s*-->', row)
            y2 = re.search(r'<!--Y2-->[^\n]*data-sort-value="([^"]+)"', row)
            if m and y2 and float(y2.group(1)) > 0:
                w.writerow([int(m.group(1)), m.group(2), f'{float(y2.group(1)):g}'])
    print('wrote', *(p.name for p in sorted(OUT.iterdir())))

if __name__ == '__main__':
    main(*sys.argv[1:6])
