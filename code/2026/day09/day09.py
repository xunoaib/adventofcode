import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import pairwise, permutations, product


def neighbors4(r, c):
    return {(r + dr, c + dc) for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]}


def printg():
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


wall = {p for p, ch in grid.items() if ch == '#'}
damaged = {p for p, ch in grid.items() if ch == '.'}
vert = {p for p, ch in grid.items() if ch == '|'}
horiz = {p for p, ch in grid.items() if ch == '-'}


CH_CONN_OFFS = {
    'F': {(0 + 1, 0), (0, 0 + 1)},
    '7': {(0 + 1, 0), (0, 0 - 1)},
    'L': {(0 - 1, 0), (0, 0 + 1)},
    'J': {(0 - 1, 0), (0, 0 - 1)},
    '|': {(0 - 1, 0), (0 + 1, 0)},
    '-': {(0, 0 - 1), (0, 0 + 1)},
    '#': set(),
}


def find_conns():

    conns = defaultdict(set)

    for (r, c), v in grid.items():
        if v == 'F':
            offs = [(r + 1, c), (r, c + 1)]
        elif v == '7':
            offs = [(r + 1, c), (r, c - 1)]
        elif v == 'L':
            offs = [(r - 1, c), (r, c + 1)]
        elif v == 'J':
            offs = [(r - 1, c), (r, c - 1)]
        elif v == '|':
            offs = [(r - 1, c), (r + 1, c)]
        elif v == '-':
            offs = [(r, c - 1), (r, c + 1)]
        elif v == '#':
            # possible = {n for n in neighbors4(r,c) if n in g and }
            continue
        elif v == '.':
            continue
        else:
            assert False, v

        for o in offs:
            conns[o].add((r, c))

    return conns


def fill_moves():

    added = set()

    for p, ns in conns.items():
        if len(ns) == 2 and grid[p] == '.':
            r, c = r1, c1 = p
            offs = {(r2 - r1, c2 - c1) for r2, c2 in ns}

            if offs == {(0 + 1, 0), (0, 0 + 1)}:
                v = 'F'
            elif offs == {(0 + 1, 0), (0, 0 - 1)}:
                v = '7'
            elif offs == {(0 - 1, 0), (0, 0 + 1)}:
                v = 'L'
            elif offs == {(0 - 1, 0), (0, 0 - 1)}:
                v = 'J'
            elif offs == {(0 - 1, 0), (0 + 1, 0)}:
                v = '|'
            elif offs == {(0, 0 - 1), (0, 0 + 1)}:
                v = '-'
            else:
                print('sheeeeet', offs)
                exit()
            grid[p] = v
            added.add(p)

    # force corner moves

    for p, v in grid.items():
        r, c = p
        if v == '.':
            # ns = {n for n in neighbors4(*p) if n in grid and grid[n] != '#'}
            ns = set()
            pu, pr, pd, pl = [
                (r + dr, c + dc) for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]
            ]
            if grid.get(pu) in list('7|F'):
                ns.add(pu)
            if grid.get(pr) in list('7J-'):
                ns.add(pr)
            if grid.get(pd) in list('|LJ'):
                ns.add(pd)
            if grid.get(pl) in list('L-F'):
                ns.add(pl)

            print(p, ns)

    return added


# while True:
#     conns = find_conns()
#     added = fill_moves()
#     print('added', len(added))
#     if not added:
#         break


def create_candidates():
    candidates = {}
    for p, ch in grid.items():
        if ch == '.':
            candidates[p] = set(CH_CONN_OFFS) - {'#'}
        else:
            candidates[p] = {ch}
    return candidates


def update_candidates():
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

    fixed = set()
    for p, ch in grid.items():
        cands = candidates[p]
        if ch == '.' and len(cands) == 1:
            grid[p] = list(cands)[0]
            fixed.add(p)

    return fixed


candidates = create_candidates()

while True:
    fixed = update_candidates()
    if not fixed:
        break

printg()

COSTS = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

costs = {}

aa = 0
for (r, c), v in grid.items():
    if v not in '#.':
        aa += COSTS[v] * (1 + r + 1000 * c)

if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0
