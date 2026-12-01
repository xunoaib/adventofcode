import sys
from collections import Counter
from math import prod

v = list(map(int, sys.stdin))
m = list(k for k, _ in Counter(v).most_common())

print('part1:', part1 := prod(m[:3]))
print('part1:', part2 := prod(m[-3:]))

assert part1 == 273992372
assert part2 == 100606968
