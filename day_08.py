from collections import Counter, defaultdict, deque

import aoc_helper
from aoc_helper import (
    Grid,
    PrioQueue,
    SparseGrid,
    decode_text,
    extract_ints,
    extract_iranges,
    extract_ranges,
    extract_uints,
    frange,
    irange,
    iter,
    list,
    map,
    multirange,
    range,
    search,
    tail_call,
)

raw = aoc_helper.fetch(8, 2026)


def parse_raw(raw: str):
    seed = raw.splitlines()[0].split()[-1]
    start, length = extract_ints(raw)
    return seed, start - 1, length


data = parse_raw(raw)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_one(data=data):
    seed, start, length = data
    i = 0
    while len(seed) <= start + length:
        segment = seed[i : 2 * i + 1]
        seed += segment[::-1]
        i += 1
    return seed[start : start + length]


aoc_helper.lazy_test(day=8, year=2026, parse=parse_raw, solution=part_one)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_two(data=data):
    seed, start, length = data

    def get(i):
        which = i
        while which >= len(seed):
            _, end, pos = next(
                (start, end, pos)
                for start, end, pos in compressed
                if pos <= which < end - start + pos
            )
            which = end - which + pos
        return seed[which]

    start += 100000000000000
    compressed = [(0, len(seed), 0)]
    i = 0
    while (last := compressed[-1])[2] + last[1] - last[0] < start + length:
        ls, le, lp = last
        compressed.append((i - 1, 2 * i, lp + le - ls))
        i += 1

    return "".join(get(i) for i in range(start, start + length))


def flip_range(range):
    start, length, direction, pos = range
    other_end = start + (length - 1) * direction
    return other_end, length, -direction, pos


aoc_helper.lazy_test(day=8, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=8, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=8, year=2026, solution=part_two, data=data)
