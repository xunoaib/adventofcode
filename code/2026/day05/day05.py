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


def gen2(v: int):
    for b, w in gen(v):
        if len(str(w)) > 4:
            yield b, v
        else:
            yield b, w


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
        # print(buts + (b,), v, w)

aa = sum(seen)

#  ---- part 2 ----

v = 0
q = [(0, v)]
moves = {v: 0}

while q:
    n, v = q.pop(0)

    for b, w in gen2(v):
        if n + 1 < moves.get(w, float('inf')):
            moves[w] = n
            q.append((n + 1, w))
            # print(buts + (b,), v, w)

bb = sum(moves)

if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0
