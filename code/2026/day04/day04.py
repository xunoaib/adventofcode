import math
import re
import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import batched, pairwise, permutations, product


def find(s: str):
    for l in range(1, len(s) + 1):
        for i in range(0, len(s)):
            sub = s[i : i + l]
            # sub *= math.ceil(len(s) / len(sub))
            # print(s, sub)
            if re.match(s, sub * 20):
                # print('found', sub)
                return sub
    return None


aa = bb = None

lines = sys.stdin.read().strip().split('\n')

aa = 0

for l in lines:
    l = l.replace('?', '.')
    if res := find(l):
        aa += len(res)


# s = sys.stdin.read()
# vs = list(tuple(map(int, s.split(','))))

# grid = {
#     (r, c): ch
#     for r, line in enumerate(lines)
#     for c, ch in enumerate(line)
# }

if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0
