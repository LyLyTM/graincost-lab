"""Bảng số cho graincost-lab (chạy: python3 benchmarks/bench.py)."""
from fractions import Fraction
import sys
sys.path.insert(0, ".")
from graincost_lab import best_grains, cost, severity_ceiling, units_and_links

GRAINS = [
    ("g1", Fraction(1, 10), 20, 7),
    ("g2", Fraction(1, 5), 60, 3),
    ("g4", Fraction(2, 5), 200, 1),
    ("g8-whole", Fraction(3, 5), 1000, 0),
]

print("Bảng 1: từ 8 ký tự — grain / đơn vị / link")
for g in (1, 2, 4, 8):
    u, l = units_and_links(8, g)
    print(f"  grain={g}: units={u} links={l}")

print("Bảng 2: grain tối ưu theo giá link (storage=1/1000)")
for lp in (0, Fraction(1, 20), Fraction(1, 10), Fraction(1, 5),
           Fraction(1, 2), 1, 2, 10):
    print(f"  link_price={float(lp):>5}: best={best_grains(GRAINS, Fraction(1, 1000), lp)}")

print("Bảng 3: trần giá link còn đọc được (ngưỡng=3, storage=1/1000)")
for name, u, s, l in GRAINS:
    c = severity_ceiling(u, s, l, Fraction(1, 1000), 3)
    print(f"  {name}: ceiling={'inf (0 link)' if c is None else str(c) + ' ~ ' + format(float(c), '.4f')}")

print("Bảng 4: chi phí whole-word theo severity (phải hằng số)")
for lp in (0, 1, 100, 10**6):
    print(f"  link_price={lp}: cost={cost(Fraction(3, 5), 1000, 0, Fraction(1, 1000), lp)}")
