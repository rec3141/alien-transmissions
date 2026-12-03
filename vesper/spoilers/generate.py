"""Generate exact expected occupancy tables for three independent detection passes."""
from fractions import Fraction
from pathlib import Path

SIGNALS = Path(__file__).resolve().parents[1] / "signals"
CASES = {
    "17": [(4096, 4), (3072, 4), (2048, 4), (1024, 4)],
    "31": [(4096, 4), (4096, 3), (4096, 2), (4096, 1)],
}

for name, frames in CASES.items():
    blocks = []
    for index, (population, eighths) in enumerate(frames, 1):
        probability = Fraction(eighths, 8)
        rows = [f"@{index:02}"]
        total_seen = 0
        for mask in range(1, 8):
            hits = mask.bit_count()
            count = population * probability**hits * (1 - probability)**(3 - hits)
            assert count.denominator == 1
            total_seen += count
            glyphs = format(mask, "03b").translate(str.maketrans("01", ".+"))
            rows.append(f"{glyphs} {count}")
        rows.append(f"=== {total_seen}")
        blocks.append("\n".join(rows))
    (SIGNALS / f"{name}.txt").write_text("\n\n".join(blocks) + "\n")
