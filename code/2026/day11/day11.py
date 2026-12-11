import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import pairwise, permutations, product

from z3 import If, Int, Solver, sat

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

print(aa := acc)

bb = 0

s = Solver()

accs = [acc0 := Int('acc_0')]
for i, line in enumerate(lines, start=1):
    _, line = line.split('acc = ')
    accp = accs[i - 1]
    line = line.replace('acc', 'accp')
    # print(i, line)
    if 'if' in line:
        l, r = line.split(' if ')
        accs.append(acci := Int(f'acc_{i}'))
        cond = eval(r)
        expr = If(cond, eval(l), accp)
        # print('>>>', acci, '||', expr)
        s.add(acci == expr)
        print(acci == expr)
    else:
        accs.append(acci := Int(f'acc_{i}'))
        expr = eval(line)
        s.add(acci == expr)
        print(acci == expr)


addz = accs[-1]
s.add(addz == 2026)

unique = set()
while s.check() == sat:
    m = s.model()
    v = m[accs[0]].as_long()
    unique.add(v)
    s.add(accs[0] != v)

bb = len(unique)

if locals().get('aa') is not None:
    print('part1:', aa)

if locals().get('bb') is not None:
    print('part2:', bb)

# assert aa == 0
# assert bb == 0
