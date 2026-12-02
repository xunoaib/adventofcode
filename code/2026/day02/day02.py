import sys
from collections import Counter

I = sys.stdin.read().strip()

S = 'roygbv' * 2

DISTS = {}
for src in S:
    for tar in S:
        src_i = S.index(src)
        tar_i = S.index(tar, src_i + 1)
        DISTS[src, tar] = tar_i - src_i


def part1():
    i = 0
    s = list(I)
    while s:
        src = S[i % len(S)]
        tar = s.pop(0)
        src_i = S.index(src)
        tar_i = S.index(tar, src_i + 1)
        i += tar_i - src_i
    return i


def part2():
    C = Counter(I)

    i = 0
    while C:
        src = S[i % len(S)]
        diff, tar = max((DISTS[src, tar], tar) for tar in C)
        i += diff

        C[tar] -= 1
        if C[tar] == 0:
            del C[tar]

    return i


print('part1:', aa := part1())
print('part2:', bb := part2())

assert aa == 3692
assert bb == 6079
