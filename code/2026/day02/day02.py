import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import cycle, pairwise, permutations, product

aa = bb = None

Z = sys.stdin.read().strip()
s = list(Z)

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
    d += e
    i += e
aa = d

s = list(Z)
C = Counter(s)

dists = {}
for x in S:
    for y in S:
        i = g.index(x)
        j = g.index(y, i + 1)
        dists[x, y] = j - i

i = 0
d = 0
while C:
    cur = S[i % len(S)]
    e, nex = max((dists[cur, k], k) for k in C)
    # idx = S.index(cur)
    # idx2 = g.index(nex, idx + 1)
    # e = idx2 - idx
    d += e
    i += e

    C[nex] -= 1
    if C[nex] == 0:
        del C[nex]

bb = d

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
