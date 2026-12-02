#!/usr/bin/env python3
"""Reference decoder for Cairn signals.

    python3 decode.py ../signals/B.txt          # summary of one signal
    python3 decode.py --check                   # every signal against its key and checksum

A signal is one line of decimal digits.  Read it two digits at a time: each pair is a
cell.  The cells fill a rectangle row by row; both sides of the rectangle are prime, so
the length of the signal fixes them.  Rows count neutrons from zero, columns count
protons from zero.  A cell holds the number of decimal digits in the count of atoms of
that nuclide the sender holds: 01 is one to nine atoms, 54 is at least 10^53.  00 means
none."""
import csv, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

def sides(cells):
    """the one way to write the cell count as a product of two primes, shorter side first"""
    for a in range(2, int(cells ** 0.5) + 1):
        if cells % a == 0:
            b = cells // a
            if all(a % d for d in range(2, int(a ** 0.5) + 1)) and all(b % d for d in range(2, int(b ** 0.5) + 1)):
                return a, b
    raise ValueError('cell count is not a product of two primes')

def decode(wire):
    """rows[N][Z] = cell value"""
    wire = wire.strip()
    assert wire.isdigit() and len(wire) % 2 == 0
    cells = [int(wire[i:i + 2]) for i in range(0, len(wire), 2)]
    width, height = sides(len(cells))          # protons across the short side, neutrons along the long one
    return [cells[n * width:(n + 1) * width] for n in range(height)]

def summary(path):
    grid = decode(Path(path).read_text())
    held = [(z, n, c) for n, row in enumerate(grid) for z, c in enumerate(row) if c]
    print(f'{path}: {len(grid[0])} x {len(grid)} cells, {len(held)} nuclides held, largest cell {max(c for _, _, c in held)}')
    print('  first rows:', ' | '.join(' '.join(f'{c:02d}' for c in row[:6]) for row in grid[:3]))
    return grid

def check():
    ok = True
    for row in csv.DictReader(open(HERE / 'summary.csv')):
        wire = (HERE.parent / 'signals' / f"{row['signal']}.txt").read_text()
        grid = decode(wire)
        key = {(int(r['Z']), int(r['N'])): int(r['cell']) for r in csv.DictReader(open(HERE / 'keys' / f"{row['signal']}.csv"))}
        got = {(z, n): c for n, r in enumerate(grid) for z, c in enumerate(r) if c}
        good = (hashlib.sha256(wire.encode()).hexdigest() == row['sha256'] and got == key and len(wire) == int(row['bytes'])
                and all(int(wire[i]) <= 5 for i in range(0, len(wire), 2)))
        print(f"signal {row['signal']}: {len(got)} nuclides, checksum and key {'match' if good else 'DO NOT MATCH'}")
        ok &= good
    return ok

if __name__ == '__main__':
    if sys.argv[1:] == ['--check']:
        sys.exit(0 if check() else 1)
    for p in sys.argv[1:]:
        summary(p)
