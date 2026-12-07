import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import pairwise, permutations, product

from z3 import Int, Solver, sat

aa = bb = None

lines = sys.stdin.read().strip().split('\n')

# s = sys.stdin.read()
# vs = list(tuple(map(int, s.split(','))))

at = {}
bt = {}
fr = {}


for line in lines:
    a, rest = line.split(' ', 1)

    if 'is at' in rest:
        x, y = map(int, rest.split(' ')[2].split(','))
        at[a] = x, y
    elif 'is between' in rest:
        *_, b, _, c = rest.split(' ')
        bt[a] = b, c
    elif 'from' in rest:
        _, g, _, b = rest.split(' ')
        xoff, yoff = map(int, g.split(','))
        fr[a] = b, xoff, yoff
    else:
        assert False, line

s = Solver()

xvars = {}
yvars = {}

for a, (x, y) in at.items():
    zx = xvars.get(a, Int(f'x_{a}'))
    zy = yvars.get(a, Int(f'y_{a}'))

    s.add(zx == x)
    s.add(zy == y)

    xvars[a] = zx
    yvars[a] = zy

for a, (b, x, y) in fr.items():
    zax = xvars.get(a, Int(f'x_{a}'))
    zay = yvars.get(a, Int(f'y_{a}'))

    zbx = xvars.get(b, Int(f'x_{b}'))
    zby = yvars.get(b, Int(f'y_{b}'))

    s.add(zax == zbx + x)
    s.add(zay == zby + y)

    xvars[a] = zax
    yvars[a] = zay
    xvars[b] = zbx
    yvars[b] = zby

for a, (b, c) in bt.items():
    zax = xvars.get(a, Int(f'x_{a}'))
    zay = yvars.get(a, Int(f'y_{a}'))
    zbx = xvars.get(b, Int(f'x_{b}'))
    zby = yvars.get(b, Int(f'y_{b}'))
    zcx = xvars.get(c, Int(f'x_{c}'))
    zcy = yvars.get(c, Int(f'y_{c}'))

    s.add(zax == zbx + (zcx - zbx) / 2)
    s.add(zay == zby + (zcy - zby) / 2)

    xvars[a] = zax
    yvars[a] = zay
    xvars[b] = zbx
    yvars[b] = zby
    xvars[c] = zcx
    yvars[c] = zcy

assert s.check() == sat

m = s.model()

aa = f'{m[xvars["SHOVEL"]].as_long()},{m[yvars["SHOVEL"]].as_long()}'

print(aa)

# exit()

grid = {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}

if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0
