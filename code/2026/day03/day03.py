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

# 2239 wrong

# # for r in range(len(G)):
# #     for c in range(len(G[0])):
# #         aa += G[r]
#
# ROWS = len(G)
# COLS = len(G[0])
#
# for r1, c1 in product(range(ROWS), range(COLS)):
#     for r2, c2 in product(range(r1, ROWS), range(COLS)):
#     print(r1, c1)
#
# # s = sys.stdin.read()
# # vs = list(tuple(map(int, s.split(','))))

if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0
