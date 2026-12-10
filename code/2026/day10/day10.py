import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import pairwise, permutations, product
from math import prod

DIRS4 = U, R, D, L = (-1, 0), (0, 1), (1, 0), (0, -1)

aa = bb = None

gs = sys.stdin.read().split('\n\n')

groups = [g.strip().split('\n') for g in gs]


def print_grid(lines):
    for r in range(len(lines)):
        for c in range(len(lines[0])):
            print(lines[r][c], end='')
        print()
    print()


def neighbors4(r, c):
    return [(r + dr, c + dc) for dr, dc in DIRS4]


def solve1(lines: list[str]):
    grid = {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}

    paths = {p for p, ch in grid.items() if ch in '@.S'}
    robots = {p for p, ch in grid.items() if ch in '@'}
    shelters = {p for p, ch in grid.items() if ch in 'S'}

    tots = []
    robot_shelters = {}

    for robot in sorted(robots):
        q = [(0, robot)]
        seen = {robot}
        c = None
        while q:
            c, p = q.pop(0)
            if p in shelters:
                robot_shelters[robot] = p
                break

            for n in neighbors4(*p):
                if n in paths and n not in seen:
                    q.append((c + 1, n))
                    seen.add(n)

        assert c is not None

        tots.append(c)

    return tots, robot_shelters


def sim2(
    lines: list[str],
    robot_shelters: dict[tuple[int, int], tuple[int, int]],
    commands: str,
):

    grid = {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}
    paths = {p for p, ch in grid.items() if ch in '@.S'}
    robots = tuple(sorted(p for p, ch in grid.items() if ch in '@'))
    shelters = tuple(robot_shelters[p] for p in robots)

    for command in commands:
        for m, ns in zip('URDL', zip(*[neighbors4(*p) for p in robots])):
            if m != command:
                continue

            robots = tuple(new if new in paths else old for new, old in zip(ns, robots))

    print('after:')
    print(robots)
    print(set(robot_shelters.values()))
    exit()


def all_shortest_paths_from(grid, paths, shelter):
    q = [(0, shelter)]
    costs = {shelter: 0}
    while q:
        g, p = q.pop(0)
        for n in neighbors4(*p):
            if n in paths and n not in costs:
                costs[n] = g + 1
                q.append((g + 1, n))
    return costs


def solve2(lines: list[str], robot_shelters: dict[tuple[int, int], tuple[int, int]]):

    def h(robots: tuple[tuple[int, int]]):
        return max(shortest_paths[p] for p in robots)

    grid = {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}
    paths = {p for p, ch in grid.items() if ch in '@.S'}
    robots = tuple(sorted(p for p, ch in grid.items() if ch in '@'))
    shelters = tuple(robot_shelters[p] for p in robots)

    shortest_paths = {}
    for shelter in shelters:
        shortest_paths |= all_shortest_paths_from(grid, paths, shelter)

    q = [(h(robots), 0, robots, '')]
    seen = {robots: 0}

    O = 'RRRRDLLLLDDDDRRUURRDD'

    while q:
        _, g, robots, ms = heappop(q)

        if robots == shelters:
            print('==== done ====')
            return g, ms

        for m, ns in zip('URDL', zip(*[neighbors4(*p) for p in robots])):
            ns = tuple((new if new in paths else old) for new, old in zip(ns, robots))
            newm = ms + m
            good = (g + 1) < seen.get(ns, float('inf'))

            if good:
                heappush(q, (g + 1 + h(ns), g + 1, ns, newm))
                seen[ns] = g + 1

            if newm == 'RRRRDL':
                print('AAAAA', good, g)

            if O.startswith(newm) and not good:
                print('YIKES', g, robots, ms, h(robots))

    assert False


sums = []
all_robot_shelters = []

for lines in groups:
    tots, robot_shelters = solve1(lines)
    all_robot_shelters.append(robot_shelters)
    sums.append(sum(tots))

print('sums', sums)
print(aa := prod(sums))

# sim2(groups[0], all_robot_shelters[0], 'RRRRDLLLLDDDDRRUURRDD')
# sim2(groups[0], all_robot_shelters[0], 'RRRRDDLLLLDDDDRRUURRDD')
# exit()

print('-' * 10)

sums = []
for lines, robot_shelters in zip(groups, all_robot_shelters):
    tot, ms = solve2(lines, robot_shelters)
    print('moves:', tot, ms)
    sums.append(tot)

print('sums', sums)
print(bb := prod(sums))

if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0
