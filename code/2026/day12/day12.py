import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import batched, pairwise, permutations, product

DIRS4 = U, R, D, L = (-1, 0), (0, 1), (1, 0), (0, -1)


def lines_to_grid(lines: list[str]):
    return {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}


def neighbors4(r, c):
    return {(r + dr, c + dc) for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]}


def explore(start: tuple[int, int], grid: dict[tuple[int, int], str]):
    q = [start]
    seen = {start}
    while q:
        p = q.pop()
        for n in neighbors4(*p):
            if grid.get(n) == '.' and n not in seen:
                seen.add(n)
                q.append(n)
    return seen


aa = bb = None

groups = sys.stdin.read().strip().split('\n\n')

recursive = {}
mundane = {}

ROOMS = []

rows = cols = 0
for room, rec, mun in batched(groups, 3):
    room = room.split('"')[1]
    ROOMS.append(room)
    recursive[room] = lines_to_grid(rec.strip().split('\n'))
    mundane[room] = lines_to_grid(mun.strip().split('\n'))

    lines = mun.strip().split('\n')
    rows = len(lines)
    cols = len(lines[0])

assert rows and cols

ROWS = rows
COLS = cols

EDGES = (
    (U_EDGE := {(0, c) for c in range(COLS)})
    | (D_EDGE := {(ROWS - 1, c) for c in range(COLS)})
    | (L_EDGE := {(r, 0) for r in range(ROWS)})
    | (R_EDGE := {(r, COLS - 1) for r in range(ROWS)})
)

COORD_DIR = (
    {p: U for p in U_EDGE}
    | {p: D for p in D_EDGE}
    | {p: L for p in L_EDGE}
    | {p: R for p in R_EDGE}
)


REACHABLE = {}

for room in ROOMS:
    espots = EDGES & set(p for p, v in mundane[room].items() if v == '.')
    assert len(espots) == 4

    REACHABLE[room] = reachable = {}
    for e in espots:
        edges = EDGES & explore(e, mundane[room]) - {e}
        edges = {COORD_DIR[p] for p in edges}
        e = COORD_DIR[e]
        reachable[e] = edges

__import__('pprint').pprint(REACHABLE)

exit()


def expand(g: dict[tuple[int, int], str]):
    pass


g = recursive['T']
for _ in range(8):
    g = expand(g)


if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0
