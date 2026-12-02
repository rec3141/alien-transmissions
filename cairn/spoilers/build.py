#!/usr/bin/env python3
"""Cairn generator.

A sender holds a stock of matter in solar proportions and may drive a beam of 1 GeV
protons through the part of it that is heavier than helium.  This script works out
how many atoms of every nuclide the sender then holds, and writes the signals.

    python3 build.py            # rewrites ../signals/*.txt, keys/*.csv and summary.csv

Three numbers define a sender: atoms held, beam power, years of running.  Everything
else is nuclear data (inputs/*.csv) and the stated assumptions below.  Pure standard
library; see README.md in this directory for sources and for what is fictional.
"""
import csv, hashlib, math
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
INF = math.inf
YEAR = 3.156e7
SYM = ("n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr "
       "Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt "
       "Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og").split()

# ---------------------------------------------------------------- the senders
# file letter -> (name used in the key, atoms held, beam watts, years of running)
SENDERS = {
    'A': ('pilot', 1e54, 1e13, 30),
    'B': ('works', 1e54, 1e26, 3000),
    'C': ('stack', 1e54, 0.0, 0),
}

# ---------------------------------------------------------------- assumptions
E_PROTON = 1.602e-10        # joules per beam proton (1 GeV); each proton makes one nuclear collision
NU_COLLISION = 5.0          # neutrons freed per collision in a thick stack of light and medium elements
NU_FISSION = 2.5            # neutrons per fission
P_FISSION = {90: 0.5, 92: 0.7}                 # chance that a collision with thorium or uranium ends in fission
LIGHT = {(1, 1): 0.3, (1, 2): 0.05, (2, 1): 0.05, (2, 2): 1.0}   # deuterons, tritons, helium-3 and alphas per collision
SECONDARY = 3e-3            # reactions by evaporated protons and alphas, per collision and unit channel weight
NEUTRON_LIFE = 3.5e-4       # seconds a freed neutron survives in the stack before it is absorbed
SF_BRANCH_U238 = 5.45e-7    # spontaneous-fission branch of uranium-238
COLD = 0.0076               # extra decades lost per proton removed without a neutron, per mass unit of target above 90
WING = 2.3                  # decades of fission yield lost per neutron beyond the end of the yield tables
MIN_LIFE = 1e-14            # shorter-lived systems are not listed
AGE = 4.6e9 * 3.156e7       # seconds the matter has existed: time for natural decay products to build up
ZMAX, AMAX = 118, 300       # edge of the extrapolated chart
# protosolar isotope fractions where they differ from terrestrial ones (after Anders & Grevesse 1989)
PROTOSOLAR = {(1, 0): 0.999966, (1, 1): 3.4e-5, (2, 1): 1.42e-4, (2, 2): 0.999858,
              (10, 10): 0.9299, (10, 11): 0.00226, (10, 12): 0.0679, (18, 18): 0.842, (18, 20): 0.158, (18, 22): 2.5e-4}
SERIES_MEMBERS = {(92, 142), (90, 140)}        # 234U and 230Th: listed as natural, but they are daughters of 238U
# thermal reactions that do not simply add a neutron: target -> [(product, share of absorptions)]
THERMAL = {(7, 7): [((6, 8), 0.96), ((7, 8), 0.04)],            # 14N(n,p)14C
           (3, 3): [((1, 2), 1.0)],                             # 6Li(n,alpha)3H
           (5, 5): [((3, 4), 1.0)],                             # 10B(n,alpha)7Li
           (8, 9): [((6, 8), 1.0)],                             # 17O(n,alpha)14C
           (17, 18): [((16, 19), 0.01), ((17, 19), 0.99)],      # 35Cl(n,p)35S
           (92, 143): [((92, 144), 0.144)]}                     # 235U: the rest fissions
# by-products that absorb thermal neutrons themselves: (capture, fission) cross-sections in barns, approximate
BURN = {(90, 143): (1500, 15), (91, 142): (39.5, 0), (92, 141): (45.5, 529), (92, 142): (99.8, 0), (92, 144): (5.1, 0),
        (93, 144): (176, 0), (94, 144): (540, 18), (94, 145): (269, 748), (94, 146): (290, 0), (94, 147): (362, 1011),
        (94, 148): (18.5, 0), (95, 146): (587, 3), (95, 148): (75, 0), (96, 146): (16, 5), (96, 147): (130, 617),
        (96, 148): (15, 1), (96, 149): (369, 2145), (96, 150): (1.2, 0.1), (91, 140): (201, 0), (90, 139): (63, 31)}
# fragments of each charge thrown out per collision with a heavy nucleus, fast enough to matter
FRAGMENTS = {3: 3e-2, 4: 1e-2, 5: 5e-3, 6: 3e-3, 7: 1.5e-3, 8: 1e-3, 9: 6e-4, 10: 5e-4, 11: 4e-4, 12: 3e-4, 13: 2e-4,
             14: 1.5e-4, 15: 1.2e-4, 16: 1e-4, 17: 7e-5, 18: 5e-5, 19: 4.5e-5, 20: 4e-5}
# channels for evaporated protons and alphas: product = target + (dZ, dN), with a relative weight
CHANNELS = [((1, -1), 1.0), ((1, 0), 1.0), ((1, -2), 1.0), ((2, 1), 1.0), ((2, 0), 1.0), ((-1, -2), 1.0), ((0, -1), 1.0),
            ((1, -3), 0.3), ((2, -1), 0.3), ((1, -4), 0.1), ((2, -2), 0.1), ((2, -3), 0.03)]

# ---------------------------------------------------------------- nuclear data
def read(name):
    with open(HERE / 'inputs' / name) as f:
        return list(csv.DictReader(f))

LIFE, DECAY, FRACTION, ABSORB = {}, {}, {}, {}
for r in read('nuclides.csv'):
    k = (int(r['Z']), int(r['N']))
    if r['mean_life_s']:
        LIFE[k] = float(r['mean_life_s'])
    DECAY[k] = [((int(z), int(n)), float(f)) for z, n, f in (p.split(':') for p in r['decays_to'].split())]
    if r['natural_fraction'] and k not in SERIES_MEMBERS:
        FRACTION[k] = float(r['natural_fraction'])
        ABSORB[k] = float(r['absorption_b']) if r['absorption_b'] else 1.0
FRACTION.update(PROTOSOLAR)
SOLAR = {int(r['Z']): float(r['atoms_per_silicon_atom']) for r in read('solar_abundances.csv')}
YIELD = {'u235': {}, 'u238': {}}
for r in read('fission_yields.csv'):
    k = (int(r['Z']), int(r['N']))
    if r['u235_thermal']:
        YIELD['u235'][k] = float(r['u235_thermal'])
    if r['u238_fast']:
        YIELD['u238'][k] = float(r['u238_fast'])
LIFE[91, 143] = 157.0       # 234Pa: almost all of it passes through the 1.2-minute isomer

# ---------------------------------------------------------------- the chart beyond the tables
def binding(z, n):
    """liquid-drop binding energy, MeV"""
    a = z + n
    if a <= 0 or z < 0 or n < 0:
        return 0.0
    b = 15.75 * a - 17.8 * a ** (2 / 3) - 0.711 * z * (z - 1) / a ** (1 / 3) - 23.7 * (n - z) ** 2 / a
    if z % 2 == 0 and n % 2 == 0:
        b += 11.18 / math.sqrt(a)
    elif z % 2 == 1 and n % 2 == 1:
        b -= 11.18 / math.sqrt(a)
    return b

def bound(z, n):
    b = binding(z, n)
    return z >= 1 and n >= 1 and b > binding(z, n - 1) and b > binding(z, n - 2) and b > binding(z - 1, n) and b > binding(z - 2, n)

def schematic_life(z, n):
    """mean life where none is tabulated: beta decay from the liquid-drop Q value, and above
    fermium a falling alpha/fission life with two shell bumps.  Fictional beyond the known chart."""
    q = max(binding(z + 1, n - 1) - binding(z, n) + 0.782, binding(z - 1, n + 1) - binding(z, n) - 0.782 if z > 1 else -1)
    t = max(2e4 / q ** 5 if q > 0.3 else 1e12, 1e-3)
    if z >= 100:
        t = min(t, 10 ** (2 - 0.5 * (z - 100) + 4 * math.exp(-((z - 108) / 3) ** 2 - ((n - 162) / 5) ** 2)
                          + 12 * math.exp(-((z - 114) / 6) ** 2 - ((n - 184) / 10) ** 2)))
    return (t if bound(z, n) else 1e-21) / math.log(2)

CHART = set(DECAY)
for z in range(1, ZMAX + 1):
    for n in range(1, int(3.2 * z) + 12):
        if z + n <= AMAX and bound(z, n):
            CHART.add((z, n))
for k in CHART:
    if k not in LIFE:
        LIFE[k] = schematic_life(*k)
        DECAY.setdefault(k, [])
CHART = {k for k in CHART if LIFE[k] >= MIN_LIFE}
ORDER = sorted(CHART)

# ---------------------------------------------------------------- what one collision makes
def zbeta(a):
    return a / (1.98 + 0.0155 * a ** (2 / 3))

def fragment_barns(a, z, at, zt):
    """cross-section for residue (a, z) from a GeV proton on target (at, zt): a simplified EPAX-style formula"""
    if a >= at or z > zt or a < 4 or (a - z) > (at - zt) or a < (0.7 if at > 150 else 0.4) * at:
        return 0.0
    s = 0.27 * (at ** (1 / 3) + 1.0 - 2.38)
    if s <= 0:
        return 0.0
    p = math.exp(-2.584 - 7.57e-3 * at)
    y = s * p * math.exp(-p * (at - a))
    x = a / at
    if x > 0.90:
        y *= 1 + 200 * (x - 0.90) ** 2
    d = (-1.087 + 3.047e-2 * a) if a >= 71.35 else 2.135e-4 * a * a
    if x > 0.80:
        d *= max(0.0, 1 - 25 * (x - 0.80) ** 2)
    r = math.exp(0.885 - 9.816e-3 * a)
    if x > 0.82:
        r *= 1 + 20 * (x - 0.82) ** 2
    zp = zbeta(a) + d - (0.4 * x ** 2 + 0.6 * x ** 4) * (zbeta(at) - zt)
    u = 1.65 if z < zp else 1.788 + 4.721e-3 * a - 1.303e-5 * a * a
    sig = y * math.sqrt(r / math.pi) * math.exp(-r * abs(zp - z) ** u)
    extra = (zt - z) - 1 - ((at - zt) - (a - z))          # protons removed beyond the first, not matched by neutrons
    if extra > 0 and at > 90:
        sig *= 10 ** (-COLD * (at - 90) * extra)
    if zt >= 90:                                            # most excited thorium and uranium residues fission instead
        sig *= 0.05
        missing = (at - zt) - (a - z)
        if z >= zt - 8 and missing > 4:
            sig *= (0.6 if z >= 88 else 0.7) ** (missing - 4)
    return sig

def per_collision(stock):
    """products per beam collision, averaged over the heavy stock, by route"""
    heavy = {k: v for k, v in stock.items() if k[0] >= 3}
    wsum = sum(v * (k[0] + k[1]) ** (2 / 3) for k, v in heavy.items())
    share = {k: v * (k[0] + k[1]) ** (2 / 3) / wsum for k, v in heavy.items()}     # collisions go by geometric size
    made = defaultdict(lambda: defaultdict(float))
    for (zt, nt), w in share.items():
        at = zt + nt
        geometric = 0.045 * at ** 0.7                       # reaction cross-section, barns
        for (z, n) in ORDER:
            if z <= zt and n <= nt:
                s = fragment_barns(z + n, z, at, zt)
                if s:
                    made[z, n]['spallation'] += w * s / geometric
        for (dz, dn), weight in CHANNELS:
            k = (zt + dz, nt + dn)
            if k in CHART:
                made[k]['evaporated protons and alphas'] += w * SECONDARY * weight
    for k, m in LIGHT.items():
        made[k]['light fragments'] += m
    # a fragment thrown out of a uranium or thorium nucleus can fuse with the next one before it stops
    for (zt, nt) in ((92, 146), (90, 142)):
        at, w = zt + nt, share.get((zt, nt), 0.0)
        for zf, m in FRAGMENTS.items():
            mean = 2.15 * zf + 0.4
            isotopes = [(a, math.exp(-0.5 * (a - mean) ** 2)) for a in range(round(mean) - 2, round(mean) + 3)]
            total = sum(x for _, x in isotopes)
            isotopes = [(a, x / total) for a, x in isotopes] + ([(48, 0.01)] if zf == 20 else [])
            for af, x in isotopes:
                leaves_with = 1.44 * zf * (zt - zf - 4) / (1.4 * (af ** (1 / 3) + (at - af - 15) ** (1 / 3)))    # MeV
                needs = 1.44 * zf * zt / (1.4 * (af ** (1 / 3) + at ** (1 / 3))) * (1 + af / at)
                slope = 12 + 0.3 * zf
                fast_enough = min(0.5, math.exp(-(needs - leaves_with) / slope))
                crossed = 3.4e19 * (6 / zf) ** 2 * slope / 15                 # target atoms per cm2 passed while above the barrier
                barns = min(0.3, 10 ** (-4.3 - 0.78 * (zt + zf - 98))) * (1.0 if zt == 92 else 0.3)
                if (zf, af) == (20, 48):
                    barns = max(barns, 2.5e-12 if zt == 92 else 3e-13)
                for lost, chance in ((3, 0.15), (4, 0.5), (5, 0.35)):
                    k = (zt + zf, nt + af - zf - lost)
                    if k in CHART:
                        made[k]['stray fusion'] += w * m * x * fast_enough * crossed * barns * 1e-24 * chance
    fission = sum(w * P_FISSION[k[0]] for k, w in share.items() if k[0] in P_FISSION)
    return made, fission

def extended(table):
    """a fission-yield table carried past its neutron-rich end"""
    out = {k: y for k, y in table.items() if k in CHART}
    last = {}
    for (z, n), y in out.items():
        if LIFE[z, n] < 1e15 and n > last.get(z, (-1, 0))[0]:
            last[z] = (n, y)
    for z, (n0, y0) in last.items():
        for dn in range(1, 12):
            if (z, n0 + dn) not in CHART:
                break
            out[z, n0 + dn] = y0 * 10 ** (-WING * dn)
    return out

def held(rate, loss, time):
    """atoms present after `time` seconds of steady production, with a loss rate per atom per second"""
    return rate * time if loss * time < 1e-12 else rate * -math.expm1(-loss * time) / loss

def barns(k):
    """thermal absorption cross-section of a nuclide sitting in the stack"""
    return ABSORB[k] if k in ABSORB else sum(BURN.get(k, (0, 0)))

def loss_rate(k, flux):
    return (0.0 if LIFE[k] == INF else 1 / LIFE[k]) + barns(k) * flux

# ---------------------------------------------------------------- one sender
def simulate(atoms, watts, years):
    time = years * YEAR
    per_si = atoms / sum(SOLAR.values())
    stock = {k: per_si * SOLAR[k[0]] * f for k, f in FRACTION.items() if k[0] in SOLAR}
    parts = defaultdict(lambda: defaultdict(float))        # nuclide -> route -> atoms
    for k, v in stock.items():
        parts[k]['stock'] = v
    made, fission_share = per_collision(stock)
    collisions = watts / E_PROTON
    beam_fission = collisions * fission_share
    # ---- neutrons: every one freed is absorbed somewhere in the heavy stock
    heavy = {k: v for k, v in stock.items() if k[0] >= 3}
    barns_held = sum(v * ABSORB[k] for k, v in heavy.items())
    freed = NU_COLLISION * collisions + NU_FISSION * beam_fission
    flux = freed / barns_held                               # absorptions per second per barn
    thermal_fission = 0.0
    inventory = defaultdict(float)                          # by-products whose history is worked out directly
    for k, n0 in heavy.items():
        s = ABSORB[k] * flux
        if not s * time:
            continue
        parts[k]['stock'] = n0 * math.exp(-s * time)
        if k == (92, 143):                                  # what uranium-235 does not capture, it fissions
            thermal_fission += n0 * -math.expm1(-s * time) * (1 - sum(f for _, f in THERMAL[k])) / time
        for d, f in THERMAL.get(k, [((k[0], k[1] + 1), 1.0)]):
            if d not in CHART:
                continue
            gap = loss_rate(d, flux) - s                    # the product is made as the parent burns, and is lost meanwhile
            now = n0 * f * s * math.exp(-s * time) * (time if abs(gap * time) < 1e-9 else -math.expm1(-gap * time) / gap)
            parts[d]['neutron capture'] += now
            if LIFE[d] != INF and d not in stock:
                inventory[d] += now
    # ---- steady production by the beam, then decay and further capture
    primary = defaultdict(float)
    for k, routes in made.items():
        for route, y in routes.items():
            primary[k] += y * collisions
    feed = defaultdict(float)                               # atoms arriving per second from decays and captures upstream
    burned = 0.0                                            # fissions per second among the by-products
    for _ in range(120):
        new = defaultdict(float)
        burned = 0.0
        for k in ORDER:
            life = LIFE[k]
            if life == INF or k in stock:
                continue
            capture, fission = BURN.get(k, (0, 0))
            n = held(primary[k] + feed[k], loss_rate(k, flux), time) + inventory[k]
            if n <= 0:
                continue
            for d, f in DECAY[k]:
                new[d] += f * n / life
            if capture:
                new[k[0], k[1] + 1] += n * capture * flux
            burned += n * fission * flux
        if all(abs(new[k] - feed[k]) <= 1e-9 * max(new[k], feed[k]) for k in set(new) | set(feed)):
            feed = new
            break
        feed = new
    thermal_fission += burned
    for k in ORDER:
        scale = held(1.0, loss_rate(k, flux), time)
        for route, y in made.get(k, {}).items():
            parts[k][route] += y * collisions * scale
        parts[k]['decay of by-products'] += feed[k] * scale
    # ---- fission products (cumulative yields already contain their precursors)
    for rate, table in ((beam_fission, 'u238'), (thermal_fission, 'u235')):
        for k, y in EXTENDED[table].items():
            parts[k]['fission in the stack'] += held(rate * y, loss_rate(k, flux), time)
    # ---- what the matter does on its own: the uranium and thorium series, and spontaneous fission
    heads = {k: parts[k]['stock'] for k in ((92, 146), (92, 143), (90, 142)) if k in stock}
    series = {}
    for _ in range(60):                                    # each member settles at (atoms arriving per second) x (its mean life)
        nxt = defaultdict(float)
        for k, n in list(heads.items()) + list(series.items()):
            for d, f in DECAY[k]:
                if LIFE[d] != INF and d not in stock:
                    nxt[d] += f * n / LIFE[k] * LIFE[d]
        if nxt == series:
            break
        series = dict(nxt)
    for k, n in series.items():
        parts[k]['uranium and thorium series'] += n
    spontaneous = parts[92, 146]['stock'] / LIFE[92, 146] * SF_BRANCH_U238 if (92, 146) in stock else 0.0
    for k, y in EXTENDED['u238'].items():
        parts[k]['spontaneous fission'] += held(spontaneous * y, 0.0 if LIFE[k] == INF else 1 / LIFE[k], AGE)
    parts[0, 1]['free neutrons'] += freed * NEUTRON_LIFE
    totals = {k: sum(v.values()) for k, v in parts.items() if k in CHART}
    facts = dict(collisions_per_s=collisions, neutrons_per_s=freed, fluence_per_cm2=flux * time * 1e24,
                 beam_fissions_per_s=beam_fission, thermal_fissions_per_s=thermal_fission, spontaneous_fissions_per_s=spontaneous,
                 heavy_atoms=sum(heavy.values()), absorption_barns=barns_held)
    return totals, parts, facts

EXTENDED = {name: extended(table) for name, table in YIELD.items()}

# ---------------------------------------------------------------- the wire
def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))

def next_prime(n):
    while not is_prime(n):
        n += 1
    return n

def cell(atoms):
    """two digits: how many decimal digits the count of atoms has; 00 for less than one atom"""
    return 0 if atoms < 1 else int(math.floor(math.log10(atoms))) + 1

def name(k):
    return f'{k[0] + k[1]}{SYM[k[0]]}'

def main():
    results = {letter: simulate(*spec[1:]) for letter, spec in SENDERS.items()}
    cells = {letter: {k: cell(v) for k, v in totals.items() if cell(v) > 0} for letter, (totals, _, _) in results.items()}
    width = next_prime(1 + max(z for c in cells.values() for z, n in c))
    height = next_prime(1 + max(n for c in cells.values() for z, n in c))
    (HERE.parent / 'signals').mkdir(exist_ok=True)
    (HERE / 'keys').mkdir(exist_ok=True)
    summary = []
    for letter, (label, atoms, watts, years) in SENDERS.items():
        totals, parts, facts = results[letter]
        grid = cells[letter]
        assert max(grid.values()) <= 99
        wire = ''.join(f'{grid.get((z, n), 0):02d}' for n in range(height) for z in range(width))
        (HERE.parent / 'signals' / f'{letter}.txt').write_text(wire)
        with open(HERE / 'keys' / f'{letter}.csv', 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['Z', 'N', 'A', 'nuclide', 'cell', 'log10_atoms', 'mean_life_s', 'main_route'])
            for (z, n) in sorted(grid, key=lambda k: (k[1], k[0])):
                route = max(parts[z, n], key=parts[z, n].get)
                w.writerow([z, n, z + n, name((z, n)), f'{grid[z, n]:02d}', f'{math.log10(totals[z, n]):.2f}',
                            'inf' if LIFE[z, n] == INF else f'{LIFE[z, n]:.4g}', route])
        summary.append(dict(signal=letter, sender=label, atoms_held=f'{atoms:g}', beam_watts=f'{watts:g}', years=years,
                            nuclides=len(grid), max_Z=max(z for z, n in grid), max_N=max(n for z, n in grid),
                            top_cell=max(grid.values()), bytes=len(wire), sha256=hashlib.sha256(wire.encode()).hexdigest(),
                            **{k: f'{v:.3g}' for k, v in facts.items()}))
    with open(HERE / 'summary.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0]))
        w.writeheader()
        w.writerows(summary)
    print(f'canvas {width} x {height} cells, {2 * width * height} digits per signal')
    for row in summary:
        print(' ', row['signal'], row['sender'], row['nuclides'], 'nuclides, Z to', row['max_Z'], 'N to', row['max_N'], row['sha256'][:16])
    return results

if __name__ == '__main__':
    main()
