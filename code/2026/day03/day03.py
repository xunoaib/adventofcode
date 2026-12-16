import sys
from itertools import combinations

lines = sys.stdin.read().strip().split('\n')

grid = {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}
trees = {p for p, v in grid.items() if v == '#'}

sets1 = set()
sets2 = set()

for a, b in combinations(trees, r=2):
    r1, c1 = a
    r2, c2 = b

    roff = r2 - r1
    coff = c2 - c1

    c = (r2 + coff, c2 - roff)
    d = (r1 + coff, c1 - roff)

    pts = frozenset((a, b, c, d))

    if len(pts) == 4 and pts.issubset(trees):
        sets2.add(pts)
        if r1 == r2 or c1 == c2:
            sets1.add(pts)


print('part1:', part1 := len(sets1))
print('part2:', part2 := len(sets2))

assert part1 == 264
assert part2 == 941
