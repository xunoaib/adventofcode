import sys

COLORS = 'roygbv'


def try_solve(s: str, length: int):
    candidates = [set() for _ in range(length)]

    for i, vals in enumerate(candidates):
        for j in range(i, len(s), length):
            if s[j] != '?':
                vals.add(s[j])

    if any(len(vals) > 1 for vals in candidates):
        return False

    return ''.join((set(COLORS) - v).pop() for v in candidates)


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

bb = len(try_solve_all(''.join(lines)))

print('part1:', aa)
print('part2:', bb)

assert aa == 8039
assert bb == 1765
