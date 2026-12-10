import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import pairwise, permutations, product
from math import prod

DIRS4 = U, R, D, L = (-1, 0), (0, 1), (1, 0), (0, -1)

aa = bb = None

gs = sys.stdin.read().split('\n\n')

groups = [g.strip().split('\n') for g in gs]


def neighbors4(r, c):
    return [(r + dr, c + dc) for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]]


def solve1(lines: list[str]):
    grid = {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}

    paths = {p for p, ch in grid.items() if ch in '@.S'}
    robots = {p for p, ch in grid.items() if ch in '@'}
    shelters = {p for p, ch in grid.items() if ch in 'S'}

    tots = []

    for robot in sorted(robots):
        q = [(0, robot)]
        seen = {robot}
        c = None
        while q:
            c, p = q.pop(0)
            if p in shelters:
                break

            for n in neighbors4(*p):
                if n in paths and n not in seen:
                    q.append((c + 1, n))
                    seen.add(n)

        assert c is not None

        tots.append(c)

    return tots


sums = []

for lines in groups:
    tots = solve1(lines)
    print(tots)
    sums.append(sum(tots))

print('sums', sums)
print(aa := prod(sums))


def solve2(lines: list[str]):
    grid = {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}

    paths = {p for p, ch in grid.items() if ch in '@.S'}
    robots = {p for p, ch in grid.items() if ch in '@'}
    shelters = {p for p, ch in grid.items() if ch in 'S'}

    q = [(0, robots)]
    seen = {frozenset(robots)}

    while q:
        c, robots = q.pop(0)
        if robots <= shelters:
            return c

        robots = list(robots)
        for ns in zip(*[neighbors4(*p) for p in robots]):
            ns = [n if n in paths else o for n, o in zip(ns, robots)]
            ns = frozenset(ns)
            if ns <= paths and ns not in seen:
                q.append((c + 1, ns))
                seen.add(ns)

    assert False


print('-' * 10)

sums = []
for lines in groups:
    tot = solve2(lines)
    print('moves:', tot)
    sums.append(tot)

print('sums', sums)
print(bb := prod(sums))

if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0
