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
# bb = f'{m[xvars["X"]].as_long()},{m[yvars["X"]].as_long()}'
# print(bb)

g = {}

for var in set(xvars | yvars):
    x = float(m[xvars[var]].as_decimal(5))
    y = float(m[yvars[var]].as_decimal(5))

    g[x, y] = '#'

minx = min(x for x, c in g)
miny = min(y for r, y in g)
maxy = max(x for x, c in g)
maxx = max(y for r, y in g)


def plot(points):
    minx = min(x for x, c in points)
    miny = min(y for r, y in points)

    gnorm = {(x - minx, y - miny) for x, y in points}
    # gnorm = {(x // 10, y // 10) for x, y in gnorm}

    minx = min(x for x, c in gnorm)
    miny = min(y for r, y in gnorm)
    maxy = max(x for x, c in gnorm)
    maxy = max(y for r, y in gnorm)

    width = maxx - minx + 1
    height = maxy - miny + 1

    im = Image.new('L', (width, height), 255)
    for p in gnorm:
        # print((x, y), p, (width, height))
        # print(p)
        im.putpixel(p, 0)

    im.save('output.png')
    # im.show()
    # im.close()
    # exit()


points = set(g)
out = set()

for a, b in combinations(sorted(points), r=2):
    # print(a, b)

    a, b = sorted([a, b])

    ax, ay = a
    bx, by = b

    if ax == bx or ay == by:
        continue

    pois = {(ax, by), (bx, ay)}

    if pois.issubset(points):
        print('corners', sorted(pois))
        out |= pois

    xoff = bx - ax
    yoff = by - ay

    if xoff % 2 or yoff % 2:
        continue

    # xcent = min(ax, bx) + xoff // 2
    # ycent = min(ay, by) + yoff // 2

    xcent = ax + xoff // 2
    ycent = ay + yoff // 2

    cent = xcent, ycent

    if cent in points:
        # print('cent', cent, a, b)
        out |= {cent, a, b}

    # pois = {cent, a, b, (ax, by), (bx, ay)}

    # if pois.issubset(points):
    #     print('yay')
    #     out |= pois

minx = min(x for x, c in points)
miny = min(y for r, y in points)
# gnorm = {(x - minx, y - miny) for x, y in points}

with open('a.csv', 'w') as f:
    f.write(f'x,y\n')
    for var in set(xvars | yvars):
        x = float(m[xvars[var]].as_decimal(5)) - minx
        y = float(m[yvars[var]].as_decimal(5)) - miny
        f.write(f'{x},{y}\n')


with open('b.csv', 'w') as f:
    f.write(f'x,y\n')
    for x, y in sorted(out):
        f.write(f'{x},{y}\n')


# def find_z3x():
#
#     xs = x1, x2, x3, x4, x5 = [Real(f'fx_{i}') for i in range(5)]
#     ys = y1, y2, y3, y4, y5 = [Real(f'fy_{i}') for i in range(5)]
#
#     s.add(x1 == x4)
#     s.add(x2 == x3)
#     s.add(y1 == y2)
#     s.add(y4 == y3)
#     s.add(x1 < x2)
#     s.add(x4 < x3)
#     s.add(y1 > y4)
#     s.add(y2 > y3)
#
#     xmid = x1 + (x2 - x1) / 2
#     ymid = y4 + (y1 - y4) / 2
#
#     s.add()


bb = f'{m[xvars["X"]].as_long()},{m[yvars["X"]].as_long()}'

# -214,-467 wrong
# 6648,15027 wrong
# 13211,14225 wrong

# assert (6648, 15027) in g

if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0
