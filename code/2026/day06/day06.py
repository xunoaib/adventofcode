import re
import sys
from collections import Counter, defaultdict
from copy import deepcopy
from heapq import heappop, heappush
from itertools import pairwise, permutations, product

# from z3 import Contains, SeqSort, Solver, Unit,


def neighbors4(r, c):
    return {(r + dr, c + dc) for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]}


def mdist(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


aa = bb = None

lines = sys.stdin.read().strip().split('\n')

conn = defaultdict(set)

for line in lines:
    ranges = [[*map(int, r.split('-'))] for r in line.split(',')]
    a, *bs = map(int, re.split(r'[\-,]', line))

    for b in bs:
        conn[b].add(a)
        conn[a].add(b)

conn = {k: sorted(v) for k, v in conn.items()}

corners = {a for a, bs in conn.items() if len(bs) == 2}
sides = {a for a, bs in conn.items() if len(bs) == 3}
inner = {a for a, bs in conn.items() if len(bs) == 4}

N = (len(sides) // 4) + 2

cornerconn = {c: conn[c] for c in corners}


def walk(corner: int):
    a, b = conn[corner]
    other_corners = corners - {corner}

    def _walk(x):

        seen = {corner, x}
        a_line = [corner, x]
        while True:
            x = next(n for n in conn[x] if n in sides | other_corners and n not in seen)
            seen.add(x)
            a_line.append(x)

            if x in other_corners:
                break

        assert len(a_line) == (len(sides) // 4) + 2, (
            f'len should be {(len(sides) // 4) + 2}, got {len(a_line)}'
        )

        return tuple(a_line)

    return [_walk(a), _walk(b)]


# find full sides
def find_full_sides():
    c = sorted(corners)[2]
    side_paths = walk(c)
    d = corners - {p[-1] for p in side_paths} - {c}
    side_paths += walk(d.pop())
    return side_paths


side_paths = find_full_sides()

# g = [[None] * N for _ in range(N)]
g = {}


def find_ordered_border():
    p1, p2, p3, p4 = deepcopy(side_paths)

    ps = [p1]
    psleft = [p2, p3, p4]

    while psleft:
        startc, *_, endc = ps[-1]
        nextp = next(p for p in psleft if endc in p)
        psleft.remove(nextp)

        if nextp[0] != endc:
            nextp = nextp[::-1]

        ps.append(nextp)

    return ps


# place borders
ps = p1, p2, p3, p4 = find_ordered_border()

for r, v in enumerate(p1):
    g[r, 0] = v

for r, v in enumerate(p3[::-1]):
    g[r, len(p3) - 1] = v

for c, v in enumerate(p2):
    g[len(p3) - 1, c] = v

for c, v in enumerate(p4[::-1]):
    g[0, c] = v


unsolved = set(conn) - set(g.values())

while unsolved:
    forced = set()

    for a in unsolved.copy():
        nbors = conn[a]
        if a in g.values():
            continue

        if sum(n in g.values() for n in nbors) >= 2:
            id_pos = {v: k for k, v in g.items()}
            nposs = [id_pos[n] for n in nbors if n in id_pos]
            # print('nposs', a, nposs)

            _spots = {
                p for p in neighbors4(*nposs[0]) if all(mdist(p, q) == 1 for q in nposs)
            }

            spots = {p for p in _spots if p not in g}

            assert len(spots) < 2

            # if not spots:
            #     # print('>>>', a, nposs, _spots, spots)
            #
            #     for p in neighbors4(*nposs[0]):
            #         print([mdist(p, q) for q in nposs])

            if spots:
                g[spots.pop()] = a

            forced.add(a)
            unsolved.remove(a)

    if not forced:
        break

G = [[''] * N for _ in range(N)]
for r in range(N):
    for c in range(N):
        v = g.get((r, c), '-')
        s = f'{v:<4}'
        # print(s, end=' ')
        G[r][c] = v
    # print()


r = c = N // 2
aa = g[r, c]

assert len([(p, v) for p, v in g.items() if -1 in p]) == 0

# h = {p: v for p, v in g.items() if v in (1, 2, 3)}


def rot(mat, n: int):
    while n:
        mat = [list(row) for row in zip(*mat[::-1])]
        n -= 1
    return mat


# assert rot(G, 1) != G
# assert rot(G, 4) == G


def hflip(mat):
    return [row[::-1] for row in mat]


def vflip(mat):
    return mat[::-1]


def transforms(mat):
    yield mat
    yield hflip(mat)
    yield vflip(mat)

    for n in range(4):
        yield rot(mat, n)
        yield rot(hflip(mat), n)
        yield rot(vflip(mat), n)
        yield rot(hflip(vflip(mat)), n)
        yield rot(vflip(hflip(mat)), n)

        yield hflip(rot(mat, n))
        yield hflip(rot(hflip(mat), n))
        yield hflip(rot(vflip(mat), n))
        yield hflip(rot(hflip(vflip(mat)), n))
        yield hflip(rot(vflip(hflip(mat)), n))

        yield vflip(rot(mat, n))
        yield vflip(rot(hflip(mat), n))
        yield vflip(rot(vflip(mat), n))
        yield vflip(rot(hflip(vflip(mat)), n))
        yield vflip(rot(vflip(hflip(mat)), n))


def norm(coords):
    minr = min(r for r, c in coords)
    minc = min(c for r, c in coords)
    return {(r - minr, c - minc) for r, c in coords}


REF, V = {(47, 30), (29, 59), (56, 35)}, 2026
# REF, V = {(11, 20), (10, 22), (12, 20)}, 7

for h in transforms(G):
    _coords = {
        (r, c): h[r][c] for r in range(N) for c in range(N) if h[r][c] in (1, 2, 3)
    }

    coords = norm(_coords)
    target = norm(REF)

    id_pos = {v: k for k, v in _coords.items()}

    # roff = 11 - id_pos[1][0]
    # coff = 20 - id_pos[1][1]

    roff = 47 - id_pos[1][0]
    coff = 30 - id_pos[1][1]

    new_poss = {(r + roff, c + coff): v for (r, c), v in _coords.items()}

    # if coords == {(47, 30), (29, 59), (56, 35)}:
    if coords == target:
        print('=' * 10)
        print(roff, coff)
        print('>>>', new_poss)
        bb = next(
            (r + roff, c + coff) for r in range(N) for c in range(N) if h[r][c] == V
        )
        bb = ','.join(map(str, bb))
        break


# print(len(g))
# print(len(sides) / 4 + 2)
# print(len(conn))

# assert len(corners | sides | inner) == len(conn)
# print(conn)

# s = sys.stdin.read()
# vs = list(tuple(map(int, s.split(','))))
# grid = {
#     (r, c): ch
#     for r, line in enumerate(lines)
#     for c, ch in enumerate(line)
# }

if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0
