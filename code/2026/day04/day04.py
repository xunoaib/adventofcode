import math
import re
import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import batched, pairwise, permutations, product

from z3 import Int, Solver
from z3.z3 import unsat


def find(s: str):
    s += '.'
    for l in range(1, len(s) + 1):
        for i in range(0, len(s)):
            sub = s[i : i + l]
            # sub *= math.ceil(len(s) / len(sub))
            # print(s, sub)
            if re.match(s, sub * 1000):
                # print('found', sub)
                return sub
    return None


# def brute(s: str):
#     n = s.count('?')
#     for p in product(*['roygbv'] * n):
#         p = list(p)
#
#         while p:
#             s = s.replace('?', p.pop(0), 1)

COLORS = 'roygbv'


def try_solve(s: str, length: int):

    inst = [Int(f'i{i}') for i in range(length)]
    r = Solver()

    for v in inst:
        r.add(v >= 0)
        r.add(v < len(COLORS))

    for i, v in enumerate(inst):
        for j in range(i, len(s), length):
            if s[j] != '?':
                r.append(v == COLORS.index(s[j]))
                # print(i, v, s[j])

    if r.check() == unsat:
        return None

    m = r.model()
    # print(m)
    return ''.join(COLORS[m[i].as_long()] for i in inst)


def try_solve_all(s: str):
    for l in range(1, len(s) + 1):
        if m := try_solve(s, l):
            return m

    assert False


def try_solve_fast(s: str, length: int):

    inst = [Int(f'i{i}') for i in range(length)]
    r = Solver()

    for v in inst:
        r.add(v >= 0)
        r.add(v < len(COLORS))

    for i, v in enumerate(inst):
        for j in range(i, len(s), length):
            if s[j] != '?':
                r.append(v == COLORS.index(s[j]))
                # print(i, v, s[j])

    if r.check() == unsat:
        return None

    m = r.model()
    # print(m)
    return ''.join(COLORS[m[i].as_long()] for i in inst)


aa = bb = None
lines = sys.stdin.read().strip().split('\n')
aa = 0

# for l in lines:
#     ans = try_solve_all(l)
#     aa += len(ans)

s2 = ''.join(lines)

# bb = 1765  # computed below

start = 1400

print(len(s2))

for length in range(start, len(s2)):
    print('trying', length)
    if m := try_solve(s2, length):
        print(m)
        bb = len(m)
        break

if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0

# part 1 wrong
# 12228
# 12228
