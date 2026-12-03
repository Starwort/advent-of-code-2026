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

raw = aoc_helper.fetch(3, 2026)


def parse_raw(raw: str):
    return Grid.from_string(raw)


data = parse_raw(raw)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_one(data=data):
    squares = 0
    for x1 in range(data.width):
        for y in range(data.height):
            for x2 in range(x1, data.width):
                if not data[y][x1] or x1 == x2 or not data[y][x2]:
                    continue
                l = x2 - x1
                if y + l >= data.height:
                    continue
                if data[y + l][x1] and data[y + l][x2]:
                    squares += 1
    return squares


aoc_helper.lazy_test(
    day=3,
    year=2026,
    parse=parse_raw,
    solution=part_one,
    test_data=(("#####\n" * 5)[:-1], 30),
)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_two(data=data):
    squares = 0
    for x1 in range(data.width):
        for y1 in range(data.height):
            for x2 in range(x1, data.width):
                for y2 in range(y1, data.height):
                    if not data[y1][x1] or (x1 == x2 and y1 == y2) or not data[y2][x2]:
                        continue
                    dx = x2 - x1
                    dy = y2 - y1
                    if dy == 0:
                        continue
                    if y2 + dx >= data.height or x1 - dy < 0:
                        continue
                    if data[y2 + dx][x2 - dy] and data[y1 + dx][x1 - dy]:
                        squares += 1
                        # tmp = SparseGrid(bool)
                        # tmp[0, 0] = False
                        # tmp[data.width - 1, data.height - 1] = False
                        # tmp[x1, y1] = True
                        # tmp[x2, y2] = True
                        # tmp[x2 - dy, y2 + dx] = True
                        # tmp[x1 - dy, y1 + dx] = True
                        # tmp.pretty_print(lambda i: ".#"[(i)], [])
    return squares


aoc_helper.lazy_test(
    day=3,
    year=2026,
    parse=parse_raw,
    solution=part_two,
    test_data=(
        """.#...
....#
.....
#....
...#.""",
        1,
    ),
)

aoc_helper.lazy_test(
    day=3,
    year=2026,
    parse=parse_raw,
    solution=part_two,
    test_data=(
        """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",
        6,
    ),
)
aoc_helper.lazy_test(
    day=3,
    year=2026,
    parse=parse_raw,
    solution=part_two,
    test_data=(
        """#.###
.##.#
##.##
.#.#.
.##.#""",
        5,
    ),
)
aoc_helper.lazy_test(
    day=3,
    year=2026,
    parse=parse_raw,
    solution=part_two,
    test_data=(
        """#######
#######
#######
#######
#######
#######
#######""",
        196,
    ),
)

aoc_helper.lazy_submit(day=3, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=3, year=2026, solution=part_two, data=data)
