"""Reconstruct population by two-pass overlap and predict the third pass."""
from fractions import Fraction
from itertools import product
from pathlib import Path

signals = Path(__file__).resolve().parents[1] / "signals"
expected = {
    "17": [4096, 3072, 2048, 1024],
    "31": [4096, 4096, 4096, 4096],
}
masks = {"".join(bits) for bits in product(".+", repeat=3)} - {"..."}
for name, populations in expected.items():
    blocks = (signals / f"{name}.txt").read_text().strip().split("\n\n")
    for index, (block, population) in enumerate(zip(blocks, populations, strict=True), 1):
        header, *rows, trailer = block.splitlines()
        cells = {key: int(value) for key, value in (row.split() for row in rows)}
        assert header == f"@{index:02}" and len(rows) == 7 and cells.keys() == masks
        assert trailer == f"=== {sum(cells.values())}"
        first, second, third = [
            sum(n for mask, n in cells.items() if mask[i] == "+") for i in range(3)
        ]
        overlap = cells["++."] + cells["+++"]
        inferred = Fraction(first * second, overlap)
        assert inferred == population
        assert first == second == third == 2560 - 512 * index
        # Estimate a common odds ratio without the +++ cell, then predict that cell.
        predicted = Fraction(cells["++."] * cells[".++"], cells[".+."])
        assert predicted == cells["+++"]
        missing = Fraction(cells["..+"] * cells[".+."], cells[".++"])
        assert missing + sum(cells.values()) == inferred
        print(name, header, "per pass", first, "population", inferred, "unseen", missing)
