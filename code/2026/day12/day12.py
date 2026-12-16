import sys
from collections import defaultdict
from itertools import batched

DIRS4 = U, R, D, L = (-1, 0), (0, 1), (1, 0), (0, -1)


def print_grid(grid):
    minr = min(r for r, _ in grid)
    minc = min(c for _, c in grid)
    maxr = max(r for r, _ in grid)
    maxc = max(c for _, c in grid)

    for r in range(minr, maxr + 1):
        for c in range(minc, maxc + 1):
            print(grid[r, c], end='')
        print()
    print()


def lines_to_grid(lines: list[str]):
    return {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}


def neighbors4(r, c):
    return [(r + dr, c + dc) for dr, dc in DIRS4]


def explore(start: tuple[int, int], grid: dict[tuple[int, int], str]):
    q = [(0, start)]
    costs = {start: 0}
    while q:
        c, p = q.pop(0)
        for n in neighbors4(*p):
            if grid.get(n) == '.' and n not in costs:
                costs[n] = c + 1
                q.append((c + 1, n))
    return costs


def expand(room: str):
    g = {}
    for (rr, rc), rch in RECURSIVE[room].items():
        for (mr, mc), mch in MUNDANE[rch].items():
            g[rr * ROWS + mr, rc * COLS + mc] = mch
    return g


aa = bb = None

groups = sys.stdin.read().strip().split('\n\n')

RECURSIVE: dict[str, dict[tuple[int, int], str]] = {}
MUNDANE: dict[str, dict[tuple[int, int], str]] = {}

ROOMS = []

rows = cols = 0
for room, rec, mun in batched(groups, 3):
    room = room.split('"')[1]
    ROOMS.append(room)
    RECURSIVE[room] = lines_to_grid(rec.strip().split('\n'))
    MUNDANE[room] = lines_to_grid(mun.strip().split('\n'))

    lines = mun.strip().split('\n')
    rows = len(lines)
    cols = len(lines[0])

ROWS = rows
COLS = cols

# full set of level 0 border coordinates
EDGES = (
    (U_EDGE := {(0, c) for c in range(COLS)})
    | (D_EDGE := {(ROWS - 1, c) for c in range(COLS)})
    | (L_EDGE := {(r, 0) for r in range(ROWS)})
    | (R_EDGE := {(r, COLS - 1) for r in range(ROWS)})
)

# maps each level 0 border coordinate to its corresponding orthogonal offset (p => U/D/L/R)
COORD0_DIR = (
    {p: U for p in U_EDGE}
    | {p: D for p in D_EDGE}
    | {p: L for p in L_EDGE}
    | {p: R for p in R_EDGE}
)


def reachable0(room: str):
    """Find the shortest paths between mundane borders (level 0: unexpanded room)"""
    edge_spots = EDGES & set(p for p, v in MUNDANE[room].items() if v == '.')
    assert len(edge_spots) == 4

    reachable = {}
    for e in edge_spots:
        all_costs = explore(e, MUNDANE[room])
        edge_costs = {k: all_costs[k] for k in EDGES - {e} if k in all_costs}
        reachable[COORD0_DIR[e]] = {
            COORD0_DIR[p]: cost for p, cost in edge_costs.items()
        }
    return reachable


# find the shortest paths to get between different edges of a 1-step recursively expanded room (361 x 361).
# i.e. expand every cell in room T to its mundane room layout.
def reachable1(room: str):

    recgrid = RECURSIVE[room]
    reachable = REACHABLE0[room]

    conns = {}

    g = {}
    for r_pos, rch in recgrid.items():
        print(r_pos, rch)
        for src, tar_edge_costs in reachable.items():
            for tar, cost in tar_edge_costs.items():
                conns[src, tar] = cost

    pass

    # for i, dir in enumerate(DIRS4):
    #     roff, coff = dir
    #     dr = rr + roff
    #     dc = rc + coff
    #     dp = (dr, dc)
    #     if dp not in recgrid:
    #         continue

    # oppdir = DIRS4[(i + 2) % 4]

    # for (mr, mc), mch in MUNDANE[rch].items():
    #     g[rr * ROWS + mr, rc * COLS + mc] = mch
    # print('>>>', rch)
    # for src, tar_costs in REACHABLE0[rch].items():
    #     for tar, cost in tar_costs.items():
    #         conns[src, tar].add()

    return g


REACHABLE0 = {room: reachable0(room) for room in ROOMS}

reachable1('T')

# g = expand('T')
# print_grid(g)

if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0
