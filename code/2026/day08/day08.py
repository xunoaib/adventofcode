import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import pairwise, permutations, product

aa = bb = None

seed = input().split()[-1]
start = int(input().split()[-1])
length = int(input().split()[-1])


def step(s: str, n: int):
    suffix = ''.join(s[n + i - 1 % len(s)] for i in range(n))
    return s + suffix[::-1]


# n = 11
# for i in range(1, n + 1):
#     seed = step(seed, i)

i = 1
while len(seed) < start + length:
    seed = step(seed, i)
    i += 1

# aa = ''.join(seed[(start + i - 1) % len(seed)] for i in range(length))
aa = ''.join(seed[start + i - 1] for i in range(length))

if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0


# wrong cwnfmhvtcnwmfnvhmfctvhmwnctvhfmwnctvvnfmwnctmhvnfmwnccfmhvnfmwnvtcfmhvnfmw
# wrong vhmfctvhmwnctvhf
