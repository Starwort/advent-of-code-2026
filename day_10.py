from collections import Counter, defaultdict, deque
from itertools import count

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

raw = aoc_helper.fetch(10, 2026)


def parse_raw(raw: str):
    return list(raw.split("\n\n")).mapped(
        lambda raw: Grid.from_string(raw, ".#S@".index)
    )


data = parse_raw(raw)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_one(data=data):
    return data.mapped(
        lambda g: g.find_all(3)
        .map(
            lambda r: len(
                next(
                    g.explore(
                        can_move=lambda a, b, c, d: d != 1,
                        return_path_when=lambda p, c: c == 2,
                        start=r,
                    )
                )
            )
            - 1
        )
        .sum()
    ).prod()


aoc_helper.lazy_test(day=10, year=2026, parse=parse_raw, solution=part_one)

log = lambda i: print(i) or i


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_two(data=data):
    return data.mapped(
        lambda g: len(log(find_broadcast_seq(g, list(g.find_all(3)))))
    ).prod()


def find_broadcast_seq(grid: Grid[int], robots: list[tuple[int, int]]):
    def try_move(r, dir):
        x, y = r
        match dir:
            case "u":
                if grid[x, y - 1] != 1:
                    return x, y - 1
                else:
                    return r
            case "d":
                if grid[x, y + 1] != 1:
                    return x, y + 1
                else:
                    return r
            case "l":
                if grid[x - 1, y] != 1:
                    return x - 1, y
                else:
                    return r
            case "r":
                if grid[x + 1, y] != 1:
                    return x + 1, y
                else:
                    return r
            case _:
                return r

    def rec_solve(robots: list[tuple[int, int]], depth, max_depth, seen):
        for direction in "udlr":
            next_robots = robots.mapped(lambda r: try_move(r, direction))
            if tuple(next_robots) in seen:
                continue
            if next_robots.all(lambda r: grid[r] == 2):
                return next_robots
            if depth < max_depth and (
                solution := rec_solve(
                    next_robots, depth + 1, max_depth, seen | {tuple(next_robots)}
                )
            ):
                return solution

    goals = list(grid.find_all(2))
    todo = goals.mapped(lambda i: (i, int()))
    heuristic_cache = {}
    for cell, score in todo:
        if heuristic_cache.get(cell, score + 1) < score:
            continue
        heuristic_cache[cell] = score
        for neighbour, kind in grid.orthogonal_neighbours(*cell):
            if kind == 1:
                continue
            todo.append((neighbour, score + 1))

    todo = PrioQueue([(0, robots, [])])
    seen = {}
    for _, positions, path in todo:
        # if seen.get(tuple(positions), float("inf")) < len(positions):
        #     continue
        if tuple(positions) in seen:
            continue
        seen[tuple(positions)] = len(path)
        # seen.add(tuple(positions))
        if positions.all(lambda r: grid[r] == 2):
            return path
        for direction in "udlr":
            next_robots = positions.mapped(lambda r: try_move(r, direction))
            if seen.get(tuple(next_robots), float("inf")) < len(next_robots):
                continue
            todo.push(
                (
                    len(path)
                    + 1
                    + next_robots.mapped(lambda r: heuristic_cache[r]).max(),
                    next_robots,
                    [*path, direction],
                )
            )
    assert False
    seen = set()
    todo = [(robots, 0)]
    while True:
        next = []
        for robots, path in todo:
            if tuple(robots) in seen:
                continue
            if robots.all(lambda r: grid[r] == 2):
                return path
            seen.add(tuple(robots))
            for direction in "udlr":
                next.append(
                    (
                        robots.mapped(lambda r: try_move(r, direction)),
                        path + 1,
                    )
                )
        todo = next
        print(len(todo))
    # for max_depth in count(3):
    #     if solution := rec_solve(robots, 0, max_depth, set()):
    #         return solution


aoc_helper.lazy_test(
    day=10,
    year=2026,
    parse=parse_raw,
    solution=part_two,
    test_data=(
        """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################""",
        21 * 16 * 34,
    ),
)

aoc_helper.lazy_submit(day=10, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=10, year=2026, solution=part_two, data=data)
