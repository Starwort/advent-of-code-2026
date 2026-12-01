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

raw = aoc_helper.fetch(1, 2026)


def parse_raw(raw: str):
    return extract_ints(raw)


data = parse_raw(raw)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_one(data=data):
    return list(Counter(data).most_common(3)).mapped(lambda i: i[0]).prod()


aoc_helper.lazy_test(day=1, year=2026, parse=parse_raw, solution=part_one)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_two(data=data):
    return list(Counter(data).most_common()[-3:]).mapped(lambda i: i[0]).prod()


aoc_helper.lazy_test(day=1, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=1, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=1, year=2026, solution=part_two, data=data)
