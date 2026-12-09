import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import pairwise, permutations, product


def neighbors4(r, c):
    return {(r + dr, c + dc) for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]}


def printg(grid):
    for r in range(ROWS):
        for c in range(ROWS):
            print(grid[r, c], end='')
        print()
    print()


aa = bb = None

lines = sys.stdin.read().strip().split('\n')

grid = {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}

ROWS = max(r for r, c in grid) + 1
COLS = max(c for r, c in grid) + 1

COSTS = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

CH_CONN_OFFS = {
    'F': {(0 + 1, 0), (0, 0 + 1)},
    '7': {(0 + 1, 0), (0, 0 - 1)},
    'L': {(0 - 1, 0), (0, 0 + 1)},
    'J': {(0 - 1, 0), (0, 0 - 1)},
    '|': {(0 - 1, 0), (0 + 1, 0)},
    '-': {(0, 0 - 1), (0, 0 + 1)},
    '#': set(),
}


def create_candidates(grid):
    candidates = {}
    for p, ch in grid.items():
        if ch == '.':
            candidates[p] = set(CH_CONN_OFFS) - {'#'}
        else:
            candidates[p] = {ch}
    return candidates


def update_candidates_once(candidates: dict[tuple[int, int], set[str]], grid):
    candidates = {p: v.copy() for p, v in candidates.items()}
    for p, cands in candidates.items():
        if len(cands) > 1:
            r, c = p
            pu, pr, pd, pl = [
                (r + dr, c + dc) for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]
            ]

            if grid.get(pu) in list('|7F'):
                candidates[p] &= set('|JL')
            if grid.get(pr) in list('-7J'):
                candidates[p] &= set('-FL')
            if grid.get(pd) in list('|LJ'):
                candidates[p] &= set('|F7')
            if grid.get(pl) in list('-LF'):
                candidates[p] &= set('-7J')

            if grid.get(pu) in list('-#LJ'):
                candidates[p] -= set('|LJ')
            if grid.get(pd) in list('-#F7'):
                candidates[p] -= set('|F7')

            if grid.get(pr) in list('|#LF'):
                candidates[p] -= set('-LF')
            if grid.get(pl) in list('|#7J'):
                candidates[p] -= set('-7J')

            if pu not in grid:
                candidates[p] -= set('|LJ')
            if pr not in grid:
                candidates[p] -= set('-FL')
            if pd not in grid:
                candidates[p] -= set('|F7')
            if pl not in grid:
                candidates[p] -= set('-7J')

    new = set()
    for p, ch in grid.items():
        cands = candidates[p]
        if ch == '.' and len(cands) == 1:
            grid[p] = list(cands)[0]
            new.add(p)

    return candidates, new


def update_candidates(candidates, grid):
    while True:
        candidates, new = update_candidates_once(candidates, grid)
        if not new or any(len(candidates[n]) == 0 for n in new):
            return candidates


candidates = create_candidates(grid)
candidates = update_candidates(candidates, grid)

printg(grid)

costs = {}

aa = 0
for (r, c), v in grid.items():
    if v not in '#.':
        aa += COSTS[v] * (1 + r + 1000 * c)

if locals().get('aa') is not None:
    print('part1:', aa)

floating = {p for p, v in grid.items() if v == '.'}

counts = []
for p, cs in candidates.items():
    if len(cs) > 1:
        print(str(p).rjust(11), '', ''.join(sorted(cs)))
        counts.append(len(cs))

# print(prod(counts))
# exit()


def explore_open(r, c):
    assert grid.get((r, c)) == '.'
    q = [(r, c)]
    seen = {(r, c)}
    while q:
        p = q.pop(0)
        for n in neighbors4(*p):
            if grid.get(n) == '.' and n not in seen:
                seen.add(n)
                q.append(n)
    return seen


seen = {}
pools = []
while floating:
    p = floating.pop()
    pool = explore_open(*p)
    floating -= pool
    seen |= {p: len(pools) for p in pool}
    pools.append(pool)

pools.sort(key=lambda pool: (len(pool), pool))

print([len(p) for p in pools])


# def valid(assignment):
#     pass


def solve_pool(grid: dict[tuple[int, int], str], pool: set[tuple[int, int]]):
    lst = sorted(pool)

    for perm in product(COSTS, repeat=len(pool)):
        g = {p: v for p, v in grid.items()}
        for p, v in zip(lst, perm):
            g[p] = v

        cands = update_candidates(candidates, g)
        if not any(len(cs) == 0 for cs in cands.values()):
            printg(g)

    # solutions = []
    # q = []
    # def dfs():
    #     pass


for i, p in enumerate(pools):
    # if len(p) < 10:
    if len(p):
        print('solving', i, 'of len', len(p))
        solve_pool(grid, p)


if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 7917554176
# assert bb == 0
