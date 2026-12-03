import sys
from itertools import combinations

lines = sys.stdin.read().strip().split('\n')

GRID = {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}
TREES = {p for p, v in GRID.items() if v == '#'}

sets1 = set()
sets2 = set()

for a, b in combinations(TREES, r=2):
    r1, c1 = a
    r2, c2 = b

    roff = r2 - r1
    coff = c2 - c1

    c = (r2 + coff, c2 - roff)
    d = (r1 + coff, c1 - roff)

    pts = frozenset((a, b, c, d))

    if len(pts) == 4 and pts.issubset(TREES):
        sets2.add(pts)

        if r1 == r2 or c1 == c2:
            sets1.add(pts)


part1 = len(sets1)
part2 = len(sets2)

print('part1:', part1)
print('part2:', part2)

assert part1 == 264
assert part2 == 941
