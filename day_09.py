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

raw = aoc_helper.fetch(9, 2026)

UP = 1
RIGHT = 2
DOWN = 4
LEFT = 8
OBSTRUCTION = -1


def parse_raw(raw: str):
    return Grid.from_string(
        raw,
        classify=lambda c: [
            0,
            OBSTRUCTION,
            UP | DOWN,
            LEFT | RIGHT,
            UP | RIGHT,
            RIGHT | DOWN,
            DOWN | LEFT,
            LEFT | UP,
        ][".#|-LF7J".index(c)],
    )


data = parse_raw(raw)


def dir(pos1, pos2):
    """Direction from pos1 to pos2"""
    x1, y1 = pos1
    x2, y2 = pos2
    return [[0, UP, DOWN][y1 - y2], LEFT, RIGHT][x1 - x2]


def extend_grid(data):
    made_any_change = False
    changed = True
    if data[0, 0] not in (OBSTRUCTION, DOWN | RIGHT):
        data[0, 0] = DOWN | RIGHT
        made_any_change = True
    if data[-1, 0] not in (OBSTRUCTION, DOWN | LEFT):
        data[-1, 0] = DOWN | LEFT
        made_any_change = True
    if data[0, -1] not in (OBSTRUCTION, UP | RIGHT):
        data[0, -1] = UP | RIGHT
        made_any_change = True
    if data[-1, -1] not in (OBSTRUCTION, UP | LEFT):
        data[-1, -1] = UP | LEFT
        made_any_change = True
    while changed:
        changed = False
        for y, row in enumerate(data.data):
            for x, cell in enumerate(row):
                if cell == -1:
                    continue
                up, right, down, left = (
                    cell & UP,
                    cell & RIGHT,
                    cell & DOWN,
                    cell & LEFT,
                )
                connected = []
                for pos, neighbour in data.orthogonal_neighbours(x, y):
                    new = 0
                    if pos == (x, y - 1) and up:
                        connected.append(pos)
                        new = neighbour | DOWN
                        if new != neighbour:
                            data[y - 1][x] = new
                            if data[x, y - 1].bit_count() > 2:
                                raise ValueError(
                                    f"Invalid source connection at {(x, y-1)}: {data[x, y-1]}"
                                )
                            changed = True
                            made_any_change = True
                    if pos == (x, y + 1) and down:
                        connected.append(pos)
                        new = neighbour | UP
                        if new != neighbour:
                            data[y + 1][x] = new
                            if data[x, y + 1].bit_count() > 2:
                                raise ValueError(
                                    f"Invalid source connection at {(x, y+1)}: {data[x, y+1]}"
                                )
                            changed = True
                            made_any_change = True
                    if pos == (x - 1, y) and left:
                        connected.append(pos)
                        new = neighbour | RIGHT
                        if new != neighbour:
                            data[y][x - 1] = new
                            if data[x - 1, y].bit_count() > 2:
                                raise ValueError(
                                    f"Invalid source connection at {(x-1, y)}: {data[x-1, y]}"
                                )
                            changed = True
                            made_any_change = True
                    if pos == (x + 1, y) and right:
                        connected.append(pos)
                        new = neighbour | LEFT
                        if new != neighbour:
                            data[y][x + 1] = new
                            if data[x + 1, y].bit_count() > 2:
                                raise ValueError(
                                    f"Invalid source connection at {(x+1, y)}: {data[x+1, y]}"
                                )
                            changed = True
                            made_any_change = True
                    if new.bit_count() > 2:
                        raise ValueError(
                            f"Produced invalid connection at {pos} (source {x,y}): {new}"
                        )
                candidate_connections = (
                    data.orthogonal_neighbours(x, y)
                    .filtered(lambda i: i[1] != -1)
                    .filtered(
                        lambda i: (i[1].bit_count() < 2)
                        or (
                            i[1].bit_count() == 2
                            and i[1]
                            & {
                                (x - 1, y): RIGHT,
                                (x + 1, y): LEFT,
                                (x, y - 1): DOWN,
                                (x, y + 1): UP,
                            }[i[0]]
                            != 0
                        )
                    )
                    .filtered(lambda i: i[0] not in connected)
                )
                if (
                    cell.bit_count() < 2
                    and candidate_connections.len() + cell.bit_count() == 2
                ):
                    for connection in candidate_connections:
                        nx, ny = connection[0]
                        data[x, y] |= dir((x, y), (nx, ny))
                        if data[x, y].bit_count() > 2:
                            raise ValueError(
                                f"Invalid source connection at {(x, y)}: {data[x, y]}"
                            )
                        changed = True
                        made_any_change = True
    return made_any_change


def print_time(data):
    return sum(
        {
            UP | DOWN: 2,
            LEFT | RIGHT: 3,
            DOWN | RIGHT: 5,
            DOWN | LEFT: 7,
            UP | RIGHT: 11,
            UP | LEFT: 13,
        }.get(cell, 0)
        * (1 + y + 1000 * x)
        for y, row in enumerate(data.data)
        for x, cell in enumerate(row)
    )


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_one(data=data):
    extend_grid(data)
    return print_time(data)


def print_grid(data, include_partial=True):
    table = {
        UP | DOWN: "│",
        LEFT | RIGHT: "─",
        DOWN | RIGHT: "┌",
        DOWN | LEFT: "┐",
        UP | RIGHT: "└",
        UP | LEFT: "┘",
        -1: "#",
        0: ".",
    }
    if include_partial:
        table |= {
            DOWN: "╷",
            UP: "╵",
            LEFT: "╴",
            RIGHT: "╶",
        }
    for row in data:
        print("".join(table.get(cell, ".") for cell in row))


assert (
    part_one(
        parse_raw(
            """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""
        )
    )
    == 1853455
)
aoc_helper.lazy_test(
    day=9,
    year=2026,
    parse=parse_raw,
    solution=part_one,
    test_data=(
        """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........""",
        1853455,
    ),
)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_two(data=data):
    import z3

    extend_grid(data)

    edges = {}

    def edge(a, b):
        if a > b:
            a, b = b, a
        (x1, y1), (x2, y2) = a, b
        return (a, b), z3.Bool(f"edge_{x1}_{y1}_{x2}_{y2}")

    solver = z3.Solver()
    edge_cache = {}
    for y, row in enumerate(data.data):
        for x, cell in enumerate(row):
            if cell == OBSTRUCTION:
                continue
            new_edges = dict(
                edge(pos, (x, y))
                for pos, other in data.orthogonal_neighbours(x, y)
                if other != OBSTRUCTION
            )
            edge_cache[x, y] = new_edges
            edges |= new_edges
            solver.add(z3.PbEq([(edge, 1) for edge in new_edges.values()], 2))
            if cell & UP:
                solver.add(edges[(x, y - 1), (x, y)])
            if cell & DOWN:
                solver.add(edges[(x, y), (x, y + 1)])
            if cell & LEFT:
                solver.add(edges[(x - 1, y), (x, y)])
            if cell & RIGHT:
                solver.add(edges[(x, y), (x + 1, y)])

    def solve():
        while True:
            if (status := solver.check()) == z3.unsat:
                raise ValueError("Could not find any valid repair")
            elif status != z3.sat:
                raise ValueError(
                    "Could not find any valid repair: " + solver.reason_unknown()
                )
            m = solver.model()
            solution = {
                edge
                for edge, on in edges.items()
                if z3.is_true(m.eval(on, model_completion=True))
            }
            neighbours = defaultdict(list)
            for a, b in solution:
                neighbours[a].append(b)
                neighbours[b].append(a)
            unseen = set(neighbours)
            loops = []
            while unseen:
                start = unseen.pop()
                loop = {start}
                todo = [start]
                while todo:
                    next = todo.pop()
                    for node in neighbours[next]:
                        if node in unseen:
                            unseen.remove(node)
                            loop.add(node)
                            todo.append(node)
                loops.append(loop)
            if len(loops) == 1:
                return solution
            for loop in loops:
                solver.add(
                    z3.Or(
                        [
                            edge
                            for node in loop
                            for (a, b), edge in edge_cache[node].items()
                            if (a in loop) != (b in loop)
                        ]
                    )
                )

    solution = solve()

    for a, b in solution:
        data[a] |= dir(a, b)
        data[b] |= dir(b, a)

    return print_time(data)


aoc_helper.lazy_test(
    day=9,
    year=2026,
    parse=parse_raw,
    solution=part_two,
    test_data=(
        """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........""",
        2663193,
    ),
)

aoc_helper.lazy_submit(day=9, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=9, year=2026, solution=part_two, data=data)
