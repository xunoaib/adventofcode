import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import cycle, pairwise, permutations, product

aa = bb = None

s = list(sys.stdin.read().strip())

print(s)

i = 0

d = 0

S = 'roygbv'

g = S * 3

while s:
    cur = S[i % len(S)]
    nex = s.pop(0)

    idx = S.index(cur)
    idx2 = g.index(nex, idx + 1)

    e = idx2 - idx
    print(cur, nex, e)
    d += e
    i += e

aa = d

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
