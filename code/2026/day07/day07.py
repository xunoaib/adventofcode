import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import combinations, pairwise, permutations, product

from z3 import Real, Solver, sat

aa = bb = None

lines = sys.stdin.read().strip().split('\n')

at = []
bt = []
fr = []


for line in lines:
    a, rest = line.split(' ', 1)

    if 'is at' in rest:
        x, y = map(int, rest.split(' ')[2].split(','))
        at.append((a, x, y))
    elif 'is between' in rest:
        *_, b, _, c = rest.split(' ')
        bt.append((a, b, c))
    elif 'from' in rest:
        _, g, _, b = rest.split(' ')
        xoff, yoff = map(int, g.split(','))
        fr.append((a, b, xoff, yoff))
    else:
        assert False, line

s = Solver()

xvars = {}
yvars = {}

for a, x, y in at:
    zx = xvars.get(a, Real(f'x_{a}'))
    zy = yvars.get(a, Real(f'y_{a}'))

    s.add(zx == x)
    s.add(zy == y)

    xvars[a] = zx
    yvars[a] = zy

for a, b, x, y in fr:
    zax = xvars.get(a, Real(f'x_{a}'))
    zay = yvars.get(a, Real(f'y_{a}'))

    zbx = xvars.get(b, Real(f'x_{b}'))
    zby = yvars.get(b, Real(f'y_{b}'))

    s.add(zax == zbx + x)
    s.add(zay == zby + y)

    xvars[a] = zax
    yvars[a] = zay
    xvars[b] = zbx
    yvars[b] = zby

for a, b, c in bt:
    zax = xvars.get(a, Real(f'x_{a}'))
    zay = yvars.get(a, Real(f'y_{a}'))
    zbx = xvars.get(b, Real(f'x_{b}'))
    zby = yvars.get(b, Real(f'y_{b}'))
    zcx = xvars.get(c, Real(f'x_{c}'))
    zcy = yvars.get(c, Real(f'y_{c}'))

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
bb = f'{m[xvars["X"]].as_long()},{m[yvars["X"]].as_long()}'

print('part1:', aa)
print('part2:', bb)

assert aa == '14381,17240'
assert bb == '13215,14202'
