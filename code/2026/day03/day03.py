import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import combinations, pairwise, permutations, product

aa = bb = None

G = lines = sys.stdin.read().strip().split('\n')

grid = {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}

trees = {p for p, v in grid.items() if v == '#'}

aa = 0

sets = set()

for a, b in combinations(trees, r=2):
    r1, c1 = a
    r2, c2 = b
    c = (r1, c2)
    d = (r2, c1)

    if abs(r1 - r2) != abs(c1 - c2):
        continue

    pts = frozenset((a, b, c, d))

    if len(pts) == 4 and pts.issubset(trees):
        sets.add(pts)


print(len(sets))
print(*sorted(sets), sep='\n')

aa = len(sets)

# -------------------- part 2

sets = set()

for a, b in combinations(sorted(trees), r=2):
    r1, c1 = a
    r2, c2 = b

    roff = r2 - r1
    coff = c2 - c1

    c = (r2 + coff, c2 - roff)
    r3, c3 = c

    d = (r3 - roff, c3 - coff)

    pts = frozenset((a, b, c, d))

    if len(pts) == 4 and pts.issubset(trees):
        sets.add(pts)


print(len(sets))
print(*sorted(sets), sep='\n')

bb = len(sets)

if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0
