import re
import sys
from collections import defaultdict


def neighbors4(r, c):
    return {(r + dr, c + dc) for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]}


def mdist(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


EDGES = defaultdict(list)

for line in sys.stdin:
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


# assign known border values

s1, s2, s3, s4 = find_ordered_border()

grid = {}

for r, v in enumerate(s1):
    grid[r, 0] = v

for c, v in enumerate(s2):
    grid[N - 1, c] = v

for r, v in enumerate(s3[::-1]):
    grid[r, N - 1] = v

for c, v in enumerate(s4[::-1]):
    grid[0, c] = v

# find and apply forced moves

undefined = set(EDGES) - set(grid.values())

while undefined:
    for src in undefined.copy():
        neighbor_ids = EDGES[src]

        if sum(n in grid.values() for n in neighbor_ids) < 2:
            continue

        id_pos = {id: pos for pos, id in grid.items()}
        neighbor_positions = [id_pos[n] for n in neighbor_ids if n in id_pos]

        spots = {
            n
            for n in neighbors4(*neighbor_positions[0])
            if all(mdist(n, q) == 1 for q in neighbor_positions) and n not in grid
        }

        grid[spots.pop()] = src
        undefined.remove(src)


part1 = grid[N // 2, N // 2]

# convert grid dict to matrix

grid_matrix = [[''] * N for _ in range(N)]
for r in range(N):
    for c in range(N):
        grid_matrix[r][c] = grid.get((r, c), '')


def hflip(mat):
    return [row[::-1] for row in mat]


def vflip(mat):
    return mat[::-1]


def rot(mat, n: int):
    while n:
        mat = [list(row) for row in zip(*mat[::-1])]
        n -= 1
    return mat


def transforms(mat):
    yield mat
    yield hflip(mat)
    yield vflip(mat)

    for n in range(4):
        yield rot(mat, n)
        yield rot(hflip(mat), n)
        yield rot(vflip(mat), n)


def norm(coords):
    minr = min(r for r, _ in coords)
    minc = min(c for _, c in coords)
    return {(r - minr, c - minc) for r, c in coords}


if IS_SAMPLE := len(grid) == 9:
    REF_POS, V = [(11, 20), (10, 22), (12, 20)], 7
else:
    REF_POS, V = [(47, 30), (29, 59), (56, 35)], 2026


# try all matrix transformations.
# find the one where relative coord offsets match,
# then shift into their final position.

part2 = None
for h in transforms(grid_matrix):
    points = {
        (r, c): h[r][c] for r in range(N) for c in range(N) if h[r][c] in (1, 2, 3)
    }

    pos1 = next(p for p in points if points[p] == 1)

    roff = REF_POS[0][0] - pos1[0]
    coff = REF_POS[0][1] - pos1[1]

    if norm(points) == norm(REF_POS):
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
