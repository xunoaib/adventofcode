import sys
from itertools import combinations

lines = sys.stdin.read().strip().split('\n')

GRID = {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}
TREES = {p for p, v in GRID.items() if v == '#'}


def solve1():
    sets = set()
    for a, b in combinations(TREES, r=2):
        r1, c1 = a
        r2, c2 = b

        c = (r1, c2)
        d = (r2, c1)

        pts = frozenset((a, b, c, d))

        if abs(r1 - r2) == abs(c1 - c2) and len(pts) == 4 and pts.issubset(TREES):
            sets.add(pts)

    return len(sets)


def solve2():
    sets = set()

    for a, b in combinations(sorted(TREES), r=2):
        r1, c1 = a
        r2, c2 = b

        roff = r2 - r1
        coff = c2 - c1

        c = (r2 + coff, c2 - roff)
        d = (r1 + coff, c1 - roff)

        pts = frozenset((a, b, c, d))

        if len(pts) == 4 and pts.issubset(TREES):
            sets.add(pts)

    return len(sets)


print('part1:', part1 := solve1())
print('part2:', part2 := solve2())

assert part1 == 264
assert part2 == 941
