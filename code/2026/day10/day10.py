import sys
from heapq import heappop, heappush
from math import prod

DIRS4 = U, R, D, L = (-1, 0), (0, 1), (1, 0), (0, -1)


def neighbors4(r, c):
    return [(r + dr, c + dc) for dr, dc in DIRS4]


def solve1(lines: list[str]):
    grid = {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}

    paths = {p for p, ch in grid.items() if ch in '@.S'}
    robots = {p for p, ch in grid.items() if ch in '@'}
    shelters = {p for p, ch in grid.items() if ch in 'S'}

    counts = []
    robot_shelters = {}  # setup for part 2

    for robot in sorted(robots):
        q = [(g := 0, robot)]
        seen = {robot}
        while q:
            g, p = q.pop(0)
            if p in shelters:
                robot_shelters[robot] = p
                break

            for n in neighbors4(*p):
                if n in paths and n not in seen:
                    seen.add(n)
                    q.append((g + 1, n))

        assert g is not None
        counts.append(g)

    return counts, robot_shelters


def all_shortest_paths_from(paths, shelter):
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

    def h(robots: tuple[tuple[int, int], ...]):
        return max(shortest_paths[p] for p in robots)

    grid = {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}
    paths = {p for p, ch in grid.items() if ch in '@.S'}
    robots = tuple(sorted(p for p, ch in grid.items() if ch in '@'))
    shelters = tuple(robot_shelters[p] for p in robots)

    shortest_paths = {}
    for shelter in shelters:
        shortest_paths |= all_shortest_paths_from(paths, shelter)

    q = [(h(robots), 0, robots)]
    seen = {robots: 0}

    while q:
        _, g, robots = heappop(q)

        if robots == shelters:
            return g

        for newbots in zip(*[neighbors4(*p) for p in robots]):
            newbots = tuple(
                new if new in paths else old for old, new in zip(robots, newbots)
            )
            if newbots not in seen:
                seen[newbots] = g + 1
                heappush(q, (g + 1 + h(newbots), g + 1, newbots))

    assert False


groups = [g.strip().split('\n') for g in sys.stdin.read().split('\n\n')]

sums = []
all_robot_shelters = []

for lines in groups:
    tots, robot_shelters = solve1(lines)
    all_robot_shelters.append(robot_shelters)
    sums.append(sum(tots))

print('part1:', part1 := prod(sums))

sums = []
for lines, robot_shelters in zip(groups, all_robot_shelters):
    tot = solve2(lines, robot_shelters)
    print('moves:', tot)
    sums.append(tot)

print('part2:', part2 := prod(sums))

assert part1 == 57388498944
assert part2 == 1097652175
