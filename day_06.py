from collections import Counter, defaultdict, deque

import aoc_helper
from aoc_helper import decode_text  # iter,
from aoc_helper import (
    Grid,
    PrioQueue,
    SparseGrid,
    extract_ints,
    extract_iranges,
    extract_ranges,
    extract_uints,
    frange,
    irange,
    list,
    map,
    multirange,
    range,
    search,
    tail_call,
)

raw = aoc_helper.fetch(6, 2026)


def parse_raw(raw: str):
    data = defaultdict(set[int])
    for line in raw.splitlines():
        light, connected = line.split("-")
        connected = set(list(connected.split(",")).mapped(int))
        data[int(light)] |= connected
        for other in connected:
            data[other].add(int(light))
    grid = list([list([next(k for k, v in data.items() if len(v) == 2)])])
    used = {grid[0][0]}
    while True:
        val = next(
            val for val in data[grid[0][-1]] if len(data[val]) <= 3 and val not in used
        )
        used.add(val)
        grid[0].append(val)
        if len(data[val]) == 2:
            break
    for row in iter(
        lambda: grid[-1]
        .mapped(lambda n: data[n] - used)
        .filtered(lambda i: i != set())
        .mapped(set.pop),
        list(),
    ):
        used |= set(row)
        grid.append(row)
    return Grid(grid)


data = parse_raw(raw)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_one(data=data):
    return data[data.width // 2, data.height // 2]


aoc_helper.lazy_test(day=6, year=2026, parse=parse_raw, solution=part_one)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_two(data=data, is_test=False):
    if is_test:
        x1, y1 = 11, 20
        x2, y2 = 10, 22
        x3, y3 = 12, 20
        target = 7
        x1, y1 = 11, 20
        x2, y2 = 10, 22
        x3, y3 = 12, 20
        target = 7
    else:
        x1, y1 = 47, 30
        x2, y2 = 29, 59
        x3, y3 = 56, 35
        target = 2026

    grid = data.to_sparse(lambda: -1)

    pos_1 = next(k for k, v in grid.items() if v == 1)
    grid = {(x - pos_1[0], y - pos_1[1]): v for (x, y), v in grid.items()}
    pos_2 = next(k for k, v in grid.items() if v == 2)
    grid = flip_grid(pos_2, x2 - x1, y2 - y1, grid)
    pos_3 = next(k for k, v in grid.items() if v == 3)
    grid = flip_grid(pos_3, x3 - x1, y3 - y1, grid)

    x, y = next(k for k, v in grid.items() if v == target)

    return f"{x+x1},{y+y1}"


def print_grid(grid):
    min_x = min(grid)[0]
    min_y = min(grid, key=lambda i: i[1])[1]
    max_x = max(grid)[0]
    max_y = max(grid, key=lambda i: i[1])[1]
    for y in irange(min_y, max_y):
        for x in irange(min_x, max_x):
            print(grid.get((x, y), 0), end=" ")
        print()


def flip_grid(pos, ex, ey, grid):
    class P:
        x = ex
        mx = -ex
        y = ey
        my = -y

    match pos:
        case (P.x, P.y):
            pass
        case (P.mx, P.y):
            grid = {(-x, y): v for (x, y), v in grid.items()}
        case (P.mx, P.my):
            grid = {(-x, -y): v for (x, y), v in grid.items()}
        case (P.x, P.my):
            grid = {(x, -y): v for (x, y), v in grid.items()}
        case (P.y, P.x):
            grid = {(y, x): v for (x, y), v in grid.items()}
        case (P.my, P.x):
            grid = {(-y, x): v for (x, y), v in grid.items()}
        case (P.my, P.mx):
            grid = {(-y, -x): v for (x, y), v in grid.items()}
        case (P.y, P.mx):
            grid = {(y, -x): v for (x, y), v in grid.items()}
    return grid


aoc_helper.lazy_test(
    day=6,
    year=2026,
    parse=parse_raw,
    solution=lambda i: part_two(i, True),
    test_data=(
        """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""",
        "12,22",
    ),
)

aoc_helper.lazy_submit(day=6, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=6, year=2026, solution=part_two, data=data)
