from collections import Counter, defaultdict, deque
import re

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

raw = aoc_helper.fetch(5, 2026)


def parse_raw(raw: str):
    return list(raw.split(" "))


data = parse_raw(raw)


def apply(button, display):
    if match := re.match(r"\[(\d)\]", button):
        display *= 10
        display += int(match.group(1))
    elif match := re.match(r"\[\*(\d+)\]", button):
        display *= int(match.group(1))
    elif match := re.match(r"\[/(\d+)\]", button):
        display //= int(match.group(1))
    elif match := re.match(r"\[(\d)->(\d)\]", button):
        display = int(str(display).replace(match.group(1), match.group(2)))
    elif button == "[oct]":
        display = int(oct(display)[2:])
    elif button == "[bksp]":
        display //= 10
    return display


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_one(data=data):
    results = set()
    for buttons in range(4).map(data.combinations_with_replacement).flatten():
        for order in list(buttons).permutations():
            display = 0
            for button in order:
                display = apply(button, display)
            results.add(display)
    return sum(results)


aoc_helper.lazy_test(day=5, year=2026, parse=parse_raw, solution=part_one)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_two(data=data):
    results = {0}

    work = [0]
    while work:
        display = work.pop()
        for button in data:
            new_display = apply(button, display)
            if new_display in results or new_display >= 10000:
                continue
            results.add(new_display)
            work.append(new_display)

    return sum(results)


aoc_helper.lazy_test(day=5, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=5, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=5, year=2026, solution=part_two, data=data)
