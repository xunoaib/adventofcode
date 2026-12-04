import sys
from itertools import batched

COLORS = 'roygbv'


def solve_len(s: str, length: int):
    s += '?' * (length - len(s) % length)
    r = ''

    for b in zip(*batched(s, length)):
        b = set(b) - {'?'}
        if len(b) > 1:
            return False
        r += b.pop() if b else 'x'

    return r


def solve(s: str):
    for l in range(1, len(s) + 1):
        if m := solve_len(s, l):
            return m
    assert False


lines = sys.stdin.read().strip().split('\n')

aa = 0
for l in lines:
    aa += len(solve(l))

bb = len(solve(''.join(lines)))

print('part1:', aa)
print('part2:', bb)

assert aa == 8039
assert bb == 1765
