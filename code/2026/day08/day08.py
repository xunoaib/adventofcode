from joblib import Memory

memory = Memory('cache')

seed = seed1 = input().split()[-1]
start = int(input().split()[-1])
length = int(input().split()[-1])


def step_naive(s: str, n: int):
    return s + ''.join(s[(n + i - 1) % len(s)] for i in range(n))[::-1]


@memory.cache
def compute_lengths(s: str, start: int, length: int):
    """
    Creates a list where each index (step number) corresponds to the total
    string length at that step.

    For example, if lengths[11] == 71, then the string at step 11 has length 71.
    """
    lengths = [len(s)]
    tot_len = len(s)
    suffix_len = 1
    while tot_len < start + length + 1:
        tot_len += suffix_len
        lengths.append(tot_len)
        suffix_len += 1
    return lengths


def step_smart(s: str, start: int, length: int):

    lengths = compute_lengths(s, start, length)

    def get_parent(c_idx: int):
        sl, tl = next((sl, tl) for sl, tl in enumerate(lengths) if tl > c_idx)
        seg_pos = tl - c_idx - 1
        src_sl = sl - 1
        return src_sl + seg_pos

    indices = []

    for idx in range(start - 1, start + length - 1):
        while idx >= len(s):
            idx = get_parent(idx)
        indices.append(idx)

    return ''.join(s[i] for i in indices)


i = 1
while len(seed1) < start + length:
    seed1 = step_naive(seed1, i)
    i += 1

part1 = ''.join(seed1[start + i - 1] for i in range(length))
print('part1:', part1)

part2 = step_smart(seed, start + 100000000000000, length)
print('part2:', part2)

if seed == 'abcde':
    assert part1 == 'dceacbed'
    assert part2 == 'edebcaac'
else:
    assert part1 == 'vhmwnmfnvhmfctvh'
    assert part2 == 'mwnctmhmwnctvhfm'
