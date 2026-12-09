import sys

import networkx as nx
from z3 import Bool, Or, PbEq, Solver, is_true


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

# each cell links to 2 neighbors, and there is ONLY one loop

cells = {p for p, v in grid.items() if v != '#'}


def link(p, n):
    return min(p, n), max(p, n)


def links(p):
    return [link(p, n) for n in neighbors4(*p) if n in cells]


E = {e: Bool(str(e)) for p in cells for e in links(p)}
s = Solver()
for r, c in cells:
    # enforce exactly two connections to other traces
    s.add(PbEq([(E[e], 1) for e in links((r, c))], 2))
    if grid[r, c] != '.':
        for dr, dc in CH_CONN_OFFS[grid[r, c]]:
            s.add(E[link((r, c), (r + dr, c + dc))])

while True:
    s.check()

    # extract all connections
    on = {e for e, v in E.items() if is_true(s.model()[v])}

    # count loops
    loops = list(nx.connected_components(nx.Graph(on)))
    print(len(loops), 'loops')
    if len(loops) == 1:
        break

    # if loops > 1, then at least one link is wrong
    for loop in loops:
        s.add(Or([E[e] for p in loop for e in links(p) if not set(e) <= loop]))

bb = 0
for r, c in cells:
    offs = {
        (dr, dc)
        for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]
        if link((r, c), (r + dr, c + dc)) in on
    }
    v = next(v for v, o in CH_CONN_OFFS.items() if o == offs)
    bb += COSTS[v] * (1 + r + 1000 * c)


if locals().get('bb') is not None:
    print('part2:', bb)

assert aa == 7917554176
assert bb == 8650695882
