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

raw = aoc_helper.fetch(6, 2026)


def parse_raw(raw: str):
    data = defaultdict(set[int])
    for line in raw.splitlines():
        light, connected = line.split("-")
        connected = set(list(connected.split(",")).mapped(int))
        data[int(light)] |= connected
        for other in connected:
            data[other].add(int(light))
    return data


data = parse_raw(raw)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_one(data=data):
    work = {k for k, v in data.items() if len(v) == 2}
    seen = set()
    while work:
        if len(work) == 1:
            return work.pop()
        next = set()
        for light in work:
            for neighbour in data[light]:
                if neighbour not in seen:
                    next.add(neighbour)
        seen |= work
        work = next


aoc_helper.lazy_test(day=6, year=2026, parse=parse_raw, solution=part_one)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_two(data=data,is_test = False):
    grid = {(0, 0): next(k for k, v in data.items() if len(v) == 2)}
    x, y = data[grid[0, 0]]
    grid[1, 0] = x
    grid[0, 1] = y
    x, y = 1, 0
    used = set(grid.values())
    # expand the diagonal frontier
    while True:
        did_anything = False
        off = 0
        while (x - off, y + off) not in grid:
            off +=1
        while (x - off, y + off) in grid:
            cx = x - off
            cy = y + off
            for neighbour in data[grid[cx, cy]]:
                if neighbour in used:
                    continue
                if any(
                    its_neighbour == grid.get((cx - 1, cy + 1))
                    for its_neighbour in data[neighbour]
                ) or ((cx-1,cy+1)not in grid and not any(
                    its_neighbour == grid.get((cx + 1, cy - 1))
                    for its_neighbour in data[neighbour]
                )):
                    grid[cx, cy + 1] = neighbour
                    did_anything = True
                else:
                    grid[cx + 1, cy] = neighbour
                    did_anything = True
                used.add(neighbour)
            off += 1
        x, y = max(grid)
        if not did_anything:
            break

    if is_test:
        x1,y1=11,20
        x2,y2=10,22
        x3,y3=12,20
        target=7
    else:
        x1,y1=47,30
        x2,y2=29,59
        x3,y3=56,35
        target=2026

    pos_1 = next(k for k, v in grid.items() if v == 1)
    grid = {(x - pos_1[0],y-pos_1[1]): v for (x,y),v in grid.items()}
    pos_2= next(k for k, v in grid.items() if v == 2)
    print_grid(grid)
    grid = flip_grid(pos_2, x2 - x1, y2 - y1, grid)
    pos_3= next(k for k, v in grid.items() if v == 3)
    print_grid(grid)
    grid = flip_grid(pos_3, x3 - x1, y3 - y1, grid)
    print_grid(grid)

    x, y = next(k for k, v in grid.items() if v == target)

    return f"{x+x1},{y+y1}"

def print_grid(grid):
    min_x = min(grid)[0]
    min_y = min(grid,key=lambda i:i[1])[1]
    max_x = max(grid)[0]
    max_y = max(grid,key=lambda i:i[1])[1]
    for y in irange(min_y,max_y):
        for x in irange(min_x,max_x):
            print(grid.get((x,y),0),end=' ')
        print()
def flip_grid(pos, ex, ey, grid):
    class P:
        x = ex
        mx = -ex
        y = ey
        my = -y

    match pos:
        case (P.x, P.y):
            print(pos, (ex,ey))
            pass
        case (P.mx, P.y):
            grid = {(-x, y): v for (x, y), v in grid.items()}
            print(pos, (ex,ey))
        case (P.mx, P.my):
            grid = {(-x, -y): v for (x, y), v in grid.items()}
            print(pos, (ex,ey))
        case (P.x, P.my):
            grid = {(x, -y): v for (x, y), v in grid.items()}
            print(pos, (ex,ey))
        case (P.y, P.x):
            grid = {(y, x): v for (x, y), v in grid.items()}
            print(pos, (ex,ey))
        case (P.my, P.x):
            grid = {(-y, x): v for (x, y), v in grid.items()}
            print(pos, (ex,ey))
        case (P.my, P.mx):
            grid = {(-y, -x): v for (x, y), v in grid.items()}
            print(pos, (ex,ey))
        case (P.y, P.mx):
            grid = {(y, -x): v for (x, y), v in grid.items()}
            print(pos, (ex,ey))
        case _:
            print(pos, (ex,ey), "no match!")
    return grid


aoc_helper.lazy_test(day=6, year=2026, parse=parse_raw, solution=lambda i: part_two(i,True),
                     test_data=(
        """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""",'12,22'))

aoc_helper.lazy_submit(day=6, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=6, year=2026, solution=part_two, data=data)
