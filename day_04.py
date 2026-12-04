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
from more_itertools import chunked

raw = aoc_helper.fetch(4, 2026)


def parse_raw(raw: str):
    return list(raw.splitlines())


data = parse_raw(raw)


def solve_barcode(barcode: str):
    for i in irange(1, len(barcode)):
        instructions = list(barcode[:i]).mapped(list)
        for subseq in chunked(barcode, i):
            for j, (a, b) in enumerate(zip(instructions, subseq)):
                a = a[0]
                if a == b or b == "?":
                    continue
                elif a == "?":
                    instructions[j][0] = b
                else:
                    break
            else:
                continue
            break
        else:
            return i


assert solve_barcode("o??v???y") == 5
assert solve_barcode("??bg?v??") == 4


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_one(data=data):
    total = 0
    for barcode in data:
        total += solve_barcode(barcode)
    return total


aoc_helper.lazy_test(day=4, year=2026, parse=parse_raw, solution=part_one)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_two(data=data):
    return solve_barcode("".join(data))


aoc_helper.lazy_test(day=4, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=4, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=4, year=2026, solution=part_two, data=data)
