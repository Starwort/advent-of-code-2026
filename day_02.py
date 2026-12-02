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

raw = aoc_helper.fetch(2, 2026)


def parse_raw(raw: str):
    return list(raw).mapped("roygbv".index)


data = parse_raw(raw)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_one(data=data):
    pos = 0
    for i in data:
        # jump to the *next* 6k + i
        rem = pos % 6
        # we're *at* 6k + rem
        dist = (i - rem) % 6
        # we need to go (i + rem) mod 6 spaces
        if dist == 0:
            dist = 6
        pos += dist
    return pos


aoc_helper.lazy_test(
    day=2, year=2026, parse=parse_raw, solution=part_one, test_data=("roygbv", 11)
)
aoc_helper.lazy_test(
    day=2, year=2026, parse=parse_raw, solution=part_one, test_data=("vbgyor", 30)
)
aoc_helper.lazy_test(
    day=2, year=2026, parse=parse_raw, solution=part_one, test_data=("vvvvvv", 35)
)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_two(data=data):
    data = data.sorted(lambda i: -i % 6)
    return part_one(data)


aoc_helper.lazy_test(
    day=2, year=2026, parse=parse_raw, solution=part_two, test_data=("vrvbvg", 33)
)
aoc_helper.lazy_test(
    day=2, year=2026, parse=parse_raw, solution=part_two, test_data=("groovyyoyo", 55)
)
aoc_helper.lazy_test(
    day=2,
    year=2026,
    parse=parse_raw,
    solution=part_two,
    test_data=("roygbvroygbvroygbv", 103),
)

aoc_helper.lazy_test(day=2, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=2, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=2, year=2026, solution=part_two, data=data)
