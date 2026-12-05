import sys
from itertools import batched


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

part1 = sum(len(solve(a)) for a in lines)
part2 = len(solve(''.join(lines)))

print('part1:', part1)
print('part2:', part2)

assert part1 == 8039
assert part2 == 1765
