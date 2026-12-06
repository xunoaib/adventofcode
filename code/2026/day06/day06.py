import re
import sys
from collections import defaultdict


def neighbors4(r, c):
    return {(r + dr, c + dc) for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]}


def mdist(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


EDGES = defaultdict(list)

for line in sys.stdin:
    ranges = [[*map(int, r.split('-'))] for r in line.split(',')]
    src, *tars = map(int, re.split(r'[\-,]', line))

    for tar in tars:
        EDGES[tar].append(src)
        EDGES[src].append(tar)

CORNERS = {src for src, tars in EDGES.items() if len(tars) == 2}
SIDES = {src for src, tars in EDGES.items() if len(tars) == 3}

N = (len(SIDES) // 4) + 2


def walk_side(corner: int):
    n1, n2 = EDGES[corner]
    other_corners = CORNERS - {corner}

    def _walk(x):
        spots = [corner, x]
        while True:
            x = next(
                n for n in EDGES[x] if n in SIDES | other_corners and n not in spots
            )
            spots.append(x)
            if x in other_corners:
                break

        return tuple(spots)

    return [_walk(n1), _walk(n2)]


def find_ordered_border():
    # collect all side segments (all four corner -> corner paths)
    corner1 = sorted(CORNERS)[0]
    side_segments = walk_side(corner1)
    corner2 = CORNERS - {path[-1] for path in side_segments} - {corner1}
    side_segments += walk_side(corner2.pop())

    # arrange/combine segments in the correct sequential order
    s1, s2, s3, s4 = side_segments
    segments, left = [s1], [s2, s3, s4]

    while left:
        *_, corner = segments[-1]
        segment = next(seg for seg in left if corner in seg)
        left.remove(segment)

        if segment[0] != corner:
            segment = segment[::-1]

        segments.append(segment)

    return segments


# assign border values

ps = p1, p2, p3, p4 = find_ordered_border()

g = {}

for r, v in enumerate(p1):
    g[r, 0] = v

for r, v in enumerate(p3[::-1]):
    g[r, N - 1] = v

for c, v in enumerate(p2):
    g[N - 1, c] = v

for c, v in enumerate(p4[::-1]):
    g[0, c] = v

# find and apply forced moves

unsolved = set(EDGES) - set(g.values())

while unsolved:
    forced = set()

    for src in unsolved.copy():
        nbors = EDGES[src]
        if src in g.values():
            continue

        if sum(n in g.values() for n in nbors) >= 2:
            id_pos = {v: k for k, v in g.items()}
            nposs = [id_pos[n] for n in nbors if n in id_pos]

            _spots = {
                p for p in neighbors4(*nposs[0]) if all(mdist(p, q) == 1 for q in nposs)
            }

            spots = {p for p in _spots if p not in g}
            assert len(spots) == 1

            if spots:
                g[spots.pop()] = src

            forced.add(src)
            unsolved.remove(src)

    if not forced:
        break

part1 = g[N // 2, N // 2]

# convert to matrix

G = [[''] * N for _ in range(N)]
for r in range(N):
    for c in range(N):
        G[r][c] = g.get((r, c), '')


def rot(mat, n: int):
    while n:
        mat = [list(row) for row in zip(*mat[::-1])]
        n -= 1
    return mat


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


def norm(coords):
    minr = min(r for r, c in coords)
    minc = min(c for r, c in coords)
    return {(r - minr, c - minc) for r, c in coords}


IS_SAMPLE = len(g) == 9

if IS_SAMPLE:
    REF, V = [(11, 20), (10, 22), (12, 20)], 7
else:
    REF, V = [(47, 30), (29, 59), (56, 35)], 2026


# try all transformations.
# find the one where relative coord offsets match,
# then shift into their final position.

part2 = None
for h in transforms(G):
    coords = {
        (r, c): h[r][c] for r in range(N) for c in range(N) if h[r][c] in (1, 2, 3)
    }

    id_pos = {v: k for k, v in coords.items()}
    roff = REF[0][0] - id_pos[1][0]
    coff = REF[0][1] - id_pos[1][1]

    if norm(coords) == norm(REF):
        bb = next(
            (r + roff, c + coff) for r in range(N) for c in range(N) if h[r][c] == V
        )
        part2 = ','.join(map(str, bb))
        break


print('part1:', part1)
print('part2:', part2)

if IS_SAMPLE:
    assert part1 == 6
    assert part2 == '12,22'
else:
    assert part1 == 1582
    assert part2 == '45,38'
