import re
import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import pairwise, permutations, product

from z3 import And, If, Int, Solver, sat, simplify

aa = bb = None

lines = sys.stdin.read().strip().split('\n')

acc = 2026

for line in lines:
    _, line = line.split('acc = ')
    if 'if' in line:
        l, r = line.split(' if ')
        if eval(r):
            acc = eval(l)
    else:
        acc = eval(line)


print('part1:', aa := acc)


def part2_slow():
    s = Solver()

    accs = [Int('acc_0')]
    for i, line in enumerate(lines, start=1):
        _, line = line.split('acc = ')
        accp = accs[i - 1]
        line = line.replace('acc', 'accp')

        if 'if' in line:
            l, r = line.split(' if ')
            accs.append(acci := Int(f'acc_{i}'))
            cond = eval(r)
            expr = If(cond, eval(l), accp)
            s.add(acci == expr)
        else:
            accs.append(acci := Int(f'acc_{i}'))
            expr = eval(line)
            s.add(acci == expr)

    addz = accs[-1]
    s.add(addz == 2026)

    unique = set()
    while s.check() == sat:
        m = s.model()
        v = m[accs[0]].as_long()
        print('found', v, 'count =', len(unique))
        unique.add(v)
        s.add(accs[0] != v)

    return len(unique)


def part2_multiverse():
    exprs = []

    accs = [Int('acc_0')]
    for i, line in enumerate(lines, start=1):
        _, line = line.split('acc = ')
        accp = accs[i - 1]
        line = line.replace('acc', 'accp')
        if 'if' in line:
            l, r = line.split(' if ')
            accs.append(acci := Int(f'acc_{i}'))
            cond = eval(r)
            expr = If(cond, eval(l), accp)
            exprs.append(acci == expr)
        else:
            accs.append(acci := Int(f'acc_{i}'))
            expr = eval(line)
            exprs.append(acci == expr)

    exprs.append(accs[-1] == 2026)

    s = Solver()
    exprs = [simplify(e) for e in exprs]
    s.add(And(*exprs))

    # __import__('pprint').pprint(exprs)
    # exit()

    print()

    unique = set()
    while s.check() == sat:
        m = s.model()
        v = m[accs[0]].as_long()
        print('found', v, 'count =', len(unique))
        unique.add(v)
        s.add(accs[0] != v)

    return len(unique)


def part2_multiverse2():
    exprs = []

    accs = [Int('acc_0')]
    for i, line in enumerate(lines, start=1):
        _, line = line.split('acc = ')
        accp = accs[i - 1]
        line = line.replace('acc', 'accp')
        if 'if' in line:
            l, r = line.split(' if ')
            accs.append(acci := Int(f'acc_{i}'))
            cond = eval(r)
            expr = If(cond, eval(l), accp)
            iffy = Int('')
            expr = 
            exprs.append(acci == expr)
        else:
            accs.append(acci := Int(f'acc_{i}'))
            expr = eval(line)
            exprs.append(acci == expr)

    exprs.append(accs[-1] == 2026)

    s = Solver()
    exprs = [simplify(e) for e in exprs]
    s.add(And(*exprs))

    # __import__('pprint').pprint(exprs)
    # exit()

    print()

    unique = set()
    while s.check() == sat:
        m = s.model()
        v = m[accs[0]].as_long()
        print('found', v, 'count =', len(unique))
        unique.add(v)
        s.add(accs[0] != v)

    return len(unique)


def gentrans():

    line = ''
    newlines = []

    for i, line in enumerate(lines, start=1):
        line = f' {line} '
        line = line.replace('acc = ', f'acc{i} = ')
        line = line.replace(' acc ', f' acc{i - 1} ')
        newlines.append(line.strip())

    newlines.append(line.split()[0] + ' == 2026')

    for line in newlines:
        print(line)

    print()


# gentrans()
# exit()


# bb = part2_slow()
# bb = part2_multiverse()
bb = part2_multiverse2()


if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0
