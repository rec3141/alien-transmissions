#!/usr/bin/env python3
"""Draw the three decoded signals as charts of nuclides: python3 chart.py  ->  chart.svg (standard library only)."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from decode import decode

HERE = Path(__file__).resolve().parent
ANCHORS = ['#fde9aa', '#fea36f', '#ed5a5f', '#ae347b', '#671b80', '#241253', '#03030f']   # light = few atoms, dark = many
INK, MUTED, GRID, AXIS = '#191919', '#666666', '#e7e7e7', '#c2c2c2'
SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
TOP = 54

def colour(cell):
    t = (cell - 1) / (TOP - 1) * (len(ANCHORS) - 1)
    i = min(int(t), len(ANCHORS) - 2)
    a, b = (tuple(int(c[j:j + 2], 16) for j in (1, 3, 5)) for c in (ANCHORS[i], ANCHORS[i + 1]))
    return '#%02x%02x%02x' % tuple(round(a[j] + (b[j] - a[j]) * (t - i)) for j in range(3))

def panel(out, grid, x0, y0, size, title, subtitle, notes=()):
    height, width = len(grid), len(grid[0])
    X = lambda n: x0 + n * size
    Y = lambda z: y0 + (width - 1 - z) * size
    out.append(f'<text x="{x0}" y="{y0 - 34}" font-size="21" font-weight="600" fill="{INK}">{title}</text>')
    out.append(f'<text x="{x0}" y="{y0 - 12}" font-size="14" fill="{MUTED}">{subtitle}</text>')
    for n in (50, 82, 126):
        out.append(f'<line x1="{X(n) + size / 2:.1f}" y1="{y0}" x2="{X(n) + size / 2:.1f}" y2="{y0 + width * size:.1f}" stroke="{GRID}"/>')
        out.append(f'<text x="{X(n) + size / 2:.1f}" y="{y0 + width * size + 16:.1f}" font-size="12" fill="{MUTED}" text-anchor="middle">{n}</text>')
    for z in (20, 50, 82):
        out.append(f'<line x1="{x0}" y1="{Y(z) + size / 2:.1f}" x2="{x0 + height * size:.1f}" y2="{Y(z) + size / 2:.1f}" stroke="{GRID}"/>')
        out.append(f'<text x="{x0 - 7}" y="{Y(z) + size / 2 + 4:.1f}" font-size="12" fill="{MUTED}" text-anchor="end">{z}</text>')
    out.append(f'<path d="M{x0} {y0}V{y0 + width * size:.1f}H{x0 + height * size:.1f}" fill="none" stroke="{AXIS}"/>')
    paths = {}
    for n, row in enumerate(grid):
        for z, c in enumerate(row):
            if c:
                paths.setdefault(c, []).append(f'M{X(n):.1f} {Y(z):.1f}h{size + 0.1:.1f}v{size + 0.1:.1f}h-{size + 0.1:.1f}z')
    out.append('<g shape-rendering="crispEdges">')
    for c in sorted(paths):
        out.append(f'<path fill="{colour(c)}" d="{"".join(paths[c])}"/>')
    out.append('</g>')
    for text, (tn, tz), (pn, pz), side in notes:
        tx, ty = X(tn), Y(tz)
        w = len(text) * 7.3 + 10
        px, py = X(pn) + size / 2, Y(pz) + size / 2
        sx = tx - 5 + (w if side == 'right' else 0 if side == 'left' else w / 2)
        sy = ty - 5 if side in ('left', 'right') else ty - 17 if side == 'top' else ty + 6
        out.append(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{px:.1f}" y2="{py:.1f}" stroke="{MUTED}" stroke-width="1.1"/>')
        out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.5" fill="{INK}" stroke="#ffffff" stroke-width="1.5"/>')
        out.append(f'<rect x="{tx - 5:.1f}" y="{ty - 17:.1f}" width="{w:.1f}" height="23" fill="#ffffff"/>')
        out.append(f'<text x="{tx:.1f}" y="{ty:.1f}" font-size="14.5" font-weight="600" fill="{INK}">{text}</text>')

def main():
    grids = {s: decode((HERE.parent / 'signals' / f'{s}.txt').read_text()) for s in 'ABC'}
    count = {s: sum(1 for row in g for c in row if c) for s, g in grids.items()}
    W = 1000
    big, small = 5.2, 2.5
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 1200" width="{W}" height="1200" font-family="system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif">',
           f'<rect width="{W}" height="1200" fill="#ffffff"/>',
           f'<text x="48" y="50" font-size="30" font-weight="600" fill="{INK}">Cairn, decoded</text>',
           f'<text x="48" y="78" font-size="15.5" fill="{MUTED}">Atoms of each nuclide the sender holds. Neutrons across, protons up.</text>']
    lx, ly, lw = 600, 40, 352
    out.append(f'<text x="{lx}" y="{ly - 9}" font-size="13.5" font-weight="600" fill="{INK}">Atoms held</text>')
    for c in range(1, TOP + 1):
        out.append(f'<rect x="{lx + (c - 1) * lw / TOP:.2f}" y="{ly}" width="{lw / TOP + 0.3:.2f}" height="14" fill="{colour(c)}"/>')
    for e in range(0, 55, 9):
        anchor = 'start' if e == 0 else 'end' if e == 54 else 'middle'
        out.append(f'<text x="{lx + e * lw / TOP:.1f}" y="{ly + 31}" font-size="12.5" fill="{MUTED}" text-anchor="{anchor}">{"1" if e == 0 else "10" + str(e).translate(SUP)}</text>')
    panel(out, grids['B'], 60, 170, big, 'Signal B: the works', f'{count["B"]:,} nuclides · 10²⁶ W of protons for 3,000 years',
          notes=[('below uranium, nothing past its 146 neutrons', (98, 34), (146, 80), 'top'),
                 ('traces to element 112', (62, 104), (157, 104), 'right'),
                 ('burned out by neutrons', (12, 80), (93, 64), 'right')])
    y2 = 170 + 113 * big + 96
    panel(out, grids['A'], 60, y2, small, 'Signal A: the pilot', f'{count["A"]:,} nuclides · 10¹³ W for 30 years')
    panel(out, grids['C'], 60 + 173 * small + 44, y2, small, 'Signal C: the stack', f'{count["C"]:,} nuclides · no beam')
    out.append(f'<text x="48" y="1184" font-size="12.5" fill="{MUTED}">All three senders are fictional and hold the same 10⁵⁴ atoms of matter in solar proportions. Charts end where less than one atom is held.</text>')
    out.append('</svg>')
    (HERE / 'chart.svg').write_text('\n'.join(out), encoding='utf-8')

if __name__ == '__main__':
    main()
