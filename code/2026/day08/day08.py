import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import pairwise, permutations, product

from joblib import Memory

memory = Memory('cache')

aa = bb = None

seed = seed_orig = input().split()[-1]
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

# ----- part 2 -----

start2 = start + 100000000000000


@memory.cache
def compute(s: str, start: int, length: int):
    lengths = [len(s)]
    tot_len = len(s)
    suffix_len = 1
    while tot_len < start + length + 1:
        tot_len += suffix_len
        lengths.append(tot_len)
        suffix_len += 1

    return lengths, suffix_len, tot_len


def step2(s: str, start: int, length: int):

    lengths, suffix_len, tot_len = compute(s, start, length)

    def get_parent(c_idx: int):
        sl, tl = next((sl, tl) for sl, tl in enumerate(lengths) if tl > c_idx)
        seg_pos = tl - c_idx - 1
        # src_tl = lengths[src_sl]
        src_sl = sl - 1
        return src_sl + seg_pos

    old_indices = list(range(start - 1, start + length - 1))
    indices = []

    for idx in old_indices:
        walk = [idx]
        while idx >= len(s):
            idx = get_parent(idx)
            walk.append(idx)
        print(s[idx], walk)
        indices.append(idx)

    print(indices)

    print(get_parent(60))

    return ''.join(s[i] for i in indices)


aa = ''.join(seed[start + i - 1] for i in range(length))

# bb = step2(seed_orig, start, length)
bb = step2(seed_orig, start2, length)


if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0


# wrong cwnfmhvtcnwmfnvhmfctvhmwnctvhfmwnctvvnfmwnctmhvnfmwnccfmhvnfmwnvtcfmhvnfmw
# wrong vhmfctvhmwnctvhf
