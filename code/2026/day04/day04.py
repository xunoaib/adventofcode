import sys

from z3 import Int, Solver
from z3.z3 import unsat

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

    if r.check() == unsat:
        return None

    m = r.model()
    return ''.join(COLORS[m[i].as_long()] for i in inst)


def try_solve_all(s: str):
    for l in range(1, len(s) + 1):
        if m := try_solve(s, l):
            return m

    assert False


aa = bb = None
lines = sys.stdin.read().strip().split('\n')
aa = 0

# ----- part 1 -----

for l in lines:
    ans = try_solve_all(l)
    aa += len(ans)

# ----- part 2 -----

s2 = ''.join(lines)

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

assert aa == 8039
assert bb == 1765
