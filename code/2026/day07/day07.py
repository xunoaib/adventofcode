import sys

from z3 import Real, Solver, sat

at, bt, fr = [], [], []  # at / between / from

for line in sys.stdin.readlines():
    a, rest = line.strip().split(' ', 1)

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
    xvars[a] = zx = xvars.get(a, Real(f'x_{a}'))
    yvars[a] = zy = yvars.get(a, Real(f'y_{a}'))

    s.add(zx == x)
    s.add(zy == y)

for a, b, x, y in fr:
    xvars[a] = zax = xvars.get(a, Real(f'x_{a}'))
    yvars[a] = zay = yvars.get(a, Real(f'y_{a}'))
    xvars[b] = zbx = xvars.get(b, Real(f'x_{b}'))
    yvars[b] = zby = yvars.get(b, Real(f'y_{b}'))

    s.add(zax == zbx + x)
    s.add(zay == zby + y)

for a, b, c in bt:
    xvars[a] = zax = xvars.get(a, Real(f'x_{a}'))
    yvars[a] = zay = yvars.get(a, Real(f'y_{a}'))
    xvars[b] = zbx = xvars.get(b, Real(f'x_{b}'))
    yvars[b] = zby = yvars.get(b, Real(f'y_{b}'))
    xvars[c] = zcx = xvars.get(c, Real(f'x_{c}'))
    yvars[c] = zcy = yvars.get(c, Real(f'y_{c}'))

    s.add(zax == zbx + (zcx - zbx) / 2)
    s.add(zay == zby + (zcy - zby) / 2)

assert s.check() == sat

m = s.model()

part1 = f'{m[xvars["SHOVEL"]].as_long()},{m[yvars["SHOVEL"]].as_long()}'
part2 = f'{m[xvars["X"]].as_long()},{m[yvars["X"]].as_long()}'

print('part1:', part1)
print('part2:', part2)

assert part1 == '14381,17240'
assert part2 == '13215,14202'
