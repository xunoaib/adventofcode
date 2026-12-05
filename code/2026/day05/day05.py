import math
import re
import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import pairwise, permutations, product

aa = bb = None

s = input()

buttons = re.findall(r'\[(.*?)\]', s)


def gen(v: int):
    for b in buttons:
        if b.isdigit():
            yield b, int(str(v) + b)
        elif b[0] == '*':
            yield b, v * int(b[1:])
        elif b[0] == '/':
            yield b, math.floor(v / int(b[1:]))
        elif '->' in b:
            x, y = b.split('->')
            yield b, int(str(v).replace(x, y))
        elif b == 'oct':
            yield b, int(oct(v)[2:])
        elif b == 'bksp':
            yield b, int(str(v)[:-1] or '0')


print(buttons)

v = 0
q = [(0, v, tuple())]
seen = {v}

while q:
    n, v, buts = q.pop(0)

    if n == 3:
        continue

    for b, w in gen(v):
        # if w not in seen:
        seen.add(w)
        q.append((n + 1, w, buts + (b,)))
        print(buts + (b,), v, w)

print(seen)
print(aa := sum(seen))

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
