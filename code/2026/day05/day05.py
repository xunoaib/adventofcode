import math
import re

BUTTONS = re.findall(r'\[(.*?)\]', input())


def neighbors(v: int):
    for b in BUTTONS:
        if b.isdigit():
            yield int(str(v) + b)
        elif b[0] == '*':
            yield v * int(b[1:])
        elif b[0] == '/':
            yield math.floor(v / int(b[1:]))
        elif '->' in b:
            x, y = b.split('->')
            yield int(str(v).replace(x, y))
        elif b == 'oct':
            yield int(oct(v)[2:])
        elif b == 'bksp':
            yield int(str(v)[:-1] or '0')


def neighbors_limit(v: int):
    for w in neighbors(v):
        yield v if len(str(w)) > 4 else w


def solve1():
    v = 0
    q = [(0, v)]
    seen = {v}

    while q:
        n, v = q.pop(0)
        if n < 3:
            for w in neighbors(v):
                seen.add(w)
                q.append((n + 1, w))

    return sum(seen)


def solve2():
    v = 0
    q = [(0, v)]
    seen = {v}

    while q:
        n, v = q.pop(0)
        for w in neighbors_limit(v):
            if w not in seen:
                seen.add(w)
                q.append((n + 1, w))

    return sum(seen)


print('part1:', part1 := solve1())
print('part2:', part2 := solve2())

assert part1 == 21665
assert part2 == 40020712
