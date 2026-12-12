from collections import Counter, defaultdict, deque
from functools import cache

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

raw = aoc_helper.fetch(12, 2026)


def parse_room(raw: str):
    name, recursive, mundane = raw.split("\n\n")
    name = name[6]
    return name, (Grid.from_string(recursive, str), Grid.from_string(mundane, str))


def parse_raw(raw: str):
    return dict(list(raw.split("\n\n\n")).mapped(parse_room))


data = parse_raw(raw)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
# def part_one(data=data):
#     @cache
#     def resolve(x: int, y: int, depth: int = 9, room: str = "T"):
#         r, m = data[room]
#         if depth <= 0:
#             return m[x, y]

#         scale = r.width ** (depth - 1)
#         rx = x // scale
#         ry = y // scale
#         lx = x % scale
#         ly = y % scale
#         child_room = r[rx, ry]
#         return resolve(lx, ly, depth - 1, child_room)

#     @cache
#     def mundane_connections(room: str):
#         m = data[room][1]
#         connections = {}
#         for y in range(m.height):
#             for x in range(m.width):
#                 if not (x in (0, m.width - 1) or y in (0, m.height - 1)):
#                     continue
#                 if m[x, y] == ".":
#                     connections[(x, y)] = {
#                         path[-1]: len(path)-1
#                         for path in m.explore(
#                             start=(x, y),
#                             can_move=lambda a,b,c,d: d == ".",
#                             return_path_when=lambda p,c: p[0] in (0, m.width - 1)
#                             or p[1] in (0, m.height - 1),
#                         )
#                     }
#         return connections

#     conn_cache = {}
#     @cache
#     def connections(room: str, depth=9):
#         if (room, depth) in conn_cache:
#             return conn_cache[room, depth]
#         if depth == 0:
#             return mundane_connections(room)
#         r = data[room][0]
#         r_size = r.width**depth
#         graph = {}
#         for y, row in enumerate(r.data):
#             for x, room in enumerate(row):
#                 if depth > 2:print("before",connections.cache_info())
#                 room_connections = connections(room, depth - 1)
#                 if depth > 2:print("after",connections.cache_info())
#                 ox = x * r_size
#                 oy = y * r_size
#                 for (rx, ry), edges in room_connections.items():
#                     graph[rx + ox, ry + oy] = {
#                         (ex + ox, ey + oy): ec for (ex, ey), ec in edges.items()
#                     }
#         for x, y in graph:
#             if (x + 1, y) in graph:
#                 graph[x, y][(x + 1, y)] = 1
#                 graph[x + 1, y][(x, y)] = 1
#             if (x, y + 1) in graph:
#                 graph[x, y][(x, y + 1)] = 1
#                 graph[x, y + 1][(x, y)] = 1
#         outer_graph = defaultdict(dict)
#         for (x, y), edges in graph.items():
#             if not (x == 0 or y == 0 or x == r_size*r.width - 1 or y == r_size*r.width - 1):
#                 continue
#             # construct every possible path from this edge to every other edge in the graph
#             work = PrioQueue([(0, x, y)])
#             seen = set()
#             for cost, cx, cy in work:
#                 if (cx, cy) in seen:
#                     continue
#                 seen.add((cx, cy))
#                 if cx == 0 or cy == 0 or cx == r_size*r.width - 1 or cy == r_size*r.width - 1:
#                     outer_graph[(x, y)][(cx, cy)] = cost
#                 else:
#                     for (nx, ny), ec in graph[cx, cy].items():
#                         work.push((cost + ec, nx, ny))
#         print(room,depth, len(outer_graph),repr(room),repr(depth), type(room), type(depth))
#         conn_cache[room, depth] = outer_graph
#         return outer_graph

#     graph = connections("T")
#     print(graph)

#     grid_size = data["T"][0].height ** 9
#     right_edge = [edges for (x, y), edges in graph.items() if x == grid_size - 1]
#     left_edge = {cost for edges in right_edge for (x,y),cost in edges.items() if edges and x == 0}

#     return min(left_edge)

#     # todo = PrioQueue([(0, 0, y, 0) for y in range(grid_size)])
#     # seen = set()
#     # for _, x, y, steps in todo:
#     #     if (x, y) in seen:
#     #         continue
#     #     seen.add((x, y))
#     #     if x == grid_size - 1:
#     #         return steps
#     #     for nx, ny in [
#     #         (x + 1, y),
#     #         (x - 1, y),
#     #         (x, y + 1),
#     #         (x, y - 1),
#     #     ]:
#     #         if 0 <= nx < grid_size and 0 <= ny < grid_size and resolve(nx, ny) == ".":
#     #             ncost = steps + 1
#     #             todo.push((ncost + grid_size - nx - 1, nx, ny, ncost))


# def part_one(data=data):
#     # overfitting ftw
#     def pathfind(
#         grid,
#         start: tuple[int, int],
#         end: tuple[int, int],
#         cost_function=(lambda from_, room, to: j - i),  # type: ignore
#         from_=0,
#         initial_cost=0,
#     )->int:
#         to_visit = PrioQueue([(initial_cost, initial_cost, start, from_)])
#         visited = set()
#         if end is None:
#             target = len(self.data[0]) - 1, len(self.data) - 1
#         else:
#             target = end

#         neighbours = grid.orthogonal_neighbours
#         heuristic = lambda x, y: abs(x - target[0]) + abs(
#             y - target[1]
#         )  # don't bother with expensive sqrt if we're not using it

#         for _heuristic_cost, cost, (x, y), from_ in to_visit:
#             if (x, y) == target:
#                 return cost + cost_function(from_, grid[x, y], [1, 0, 3, 2][from_])
#             if (x, y) in visited:
#                 continue
#             visited.add((x, y))
#             for neighbour, value in neighbours(x, y):
#                 dir = [(x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)].index(neighbour)
#                 next_cost = cost + cost_function(from_, grid[x, y], dir)
#                 if next_cost < float("inf"):
#                     to_visit.push(
#                     (
#                         next_cost,
#                         next_cost,
#                         neighbour,
#                         [1, 0, 3, 2][dir],
#                     )
#                 )
#         return float('inf') #type:ignore

#     size = data["T"][0].height
#     midpoint = size // 2

#     precomputed_costs = defaultdict(dict)
#     for depth in range(9):
#         print(depth)
#         for room, (recursive, mundane) in data.items():
#             grid = recursive if depth > 0 else mundane
#             precomputed_costs[room][depth] = [
#                 # Up
#                 [
#                     float("inf"),
#                     pathfind(
#                         grid,
#                         start=(midpoint, 0),
#                         end=(midpoint, size - 1),
#                         cost_function=lambda from_, val, to: (
#                             [1, float('inf')][val == '#']
#                             if depth == 0
#                             else precomputed_costs[val][depth - 1][from_][to]
#                         ),
#                         ),
#                     pathfind(
#                         grid,
#                         start=(midpoint, 0),
#                         end=(0, midpoint),
#                         cost_function=lambda from_, val, to: (
#                             [1, float('inf')][val == '#']
#                             if depth == 0
#                             else precomputed_costs[val][depth - 1][from_][to]
#                         ),
#                         ),
#                     pathfind(
#                         grid,
#                         start=(midpoint, 0),
#                         end=(size - 1, midpoint),
#                         cost_function=lambda from_, val, to: (
#                             [1, float('inf')][val == '#']
#                             if depth == 0
#                             else precomputed_costs[val][depth - 1][from_][to]
#                         ),
#                         ),
#                 ],
#                 # Down
#                 [
#                     pathfind(
#                         grid,
#                         start=(midpoint, size - 1),
#                         end=(midpoint, 0),
#                         cost_function=lambda from_, val, to: (
#                             [1, float('inf')][val == '#']
#                             if depth == 0
#                             else precomputed_costs[val][depth - 1][from_][to]
#                         ),
#                         from_=1
#                     ),
#                     float("inf"),
#                     pathfind(
#                         grid,
#                         start=(midpoint, size - 1),
#                         end=(0, midpoint),
#                         cost_function=lambda from_, val, to: (
#                             [1, float('inf')][val == '#']
#                             if depth == 0
#                             else precomputed_costs[val][depth - 1][from_][to]
#                         ),
#                         from_=1
#                     ),
#                     pathfind(
#                         grid,
#                         start=(midpoint, size - 1),
#                         end=(size - 1, midpoint),
#                         cost_function=lambda from_, val, to: (
#                             [1, float('inf')][val == '#']
#                             if depth == 0
#                             else precomputed_costs[val][depth - 1][from_][to]
#                         ),
#                         from_=1
#                     ),
#                 ],
#                 # Left
#                 [
#                     pathfind(grid,
#                         start=(0, midpoint),
#                         end=(midpoint, 0),
#                         cost_function=lambda from_, val, to: (
#                             [1, float('inf')][val == '#']
#                             if depth == 0
#                             else precomputed_costs[val][depth - 1][from_][to]
#                         ),
#                         from_=2
#                     ),
#                     pathfind(grid,
#                         start=(0, midpoint),
#                         end=(midpoint, size - 1),
#                         cost_function=lambda from_, val, to: (
#                             [1, float('inf')][val == '#']
#                             if depth == 0
#                             else precomputed_costs[val][depth - 1][from_][to]
#                         ),
#                         from_=2
#                     ),
#                     float("inf"),
#                     pathfind(grid,
#                         start=(0, midpoint),
#                         end=(size - 1, midpoint),
#                         cost_function=lambda from_, val, to: (
#                             [1, float('inf')][val == '#']
#                             if depth == 0
#                             else precomputed_costs[val][depth - 1][from_][to]
#                         ),
#                         from_=2
#                     ),
#                 ],
#                 # Right
#                 [
#                     pathfind(grid,
#                         start=(size - 1, midpoint),
#                         end=(midpoint, 0),
#                         cost_function=lambda from_, val, to: (
#                             [1, float('inf')][val == '#']
#                             if depth == 0
#                             else precomputed_costs[val][depth - 1][from_][to]
#                         ),
#                         from_=3
#                     ),
#                     pathfind(grid,
#                         start=(size - 1, midpoint),
#                         end=(midpoint, size - 1),
#                         cost_function=lambda from_, val, to: (
#                             [1, float('inf')][val == '#']
#                             if depth == 0
#                             else precomputed_costs[val][depth - 1][from_][to]
#                         ),
#                         from_=3
#                     ),
#                     pathfind(grid,
#                         start=(size - 1, midpoint),
#                         end=(0, midpoint),
#                         cost_function=lambda from_, val, to: (
#                             [1, float('inf')][val == '#']
#                             if depth == 0
#                             else precomputed_costs[val][depth - 1][from_][to]
#                         ),
#                         from_=3
#                     ),
#                     float("inf"),
#                 ],
#             ]
#     for room in precomputed_costs:
#         for depth in precomputed_costs[room]:
#             print(room if depth == 0 else ' ',depth, end='')
#             for from_, row in enumerate(precomputed_costs[room][depth]):
#                 _,d,l,r = row
#                 if from_ == 0:
#                     if d < float('inf'):
#                         print(f"\t│{d}", end='')
#                     if l < float('inf'):
#                         print(f"\t┘{l}", end='')
#                     if r < float('inf'):
#                         print(f"\t└{r}", end='')
#                 elif from_ == 1:
#                     if l < float('inf'):
#                         print(f"\t┐{l}", end='')
#                     if r < float('inf'):
#                         print(f"\t┌{r}", end='')
#                 elif from_ == 2 and r < float('inf'):
#                         print(f"\t─{r}", end='')
#             print()
#     return min(
#         pathfind(
#             data["T"][0],
#             start=(0, y),
#             end=(size - 1, z),
#             from_=2,
#             cost_function=lambda from_, val, to: (
#                 precomputed_costs[val][8][from_][to]
#             ),
#         )-1
#         for y in range(data["T"][0].height)
#         for z in range(data["T"][0].width)
#     )


def part_one(data=data):
    def collapse_room(room, steps, doors, dir):
        vals = {}
        work = [(0, *doors[dir])]
        for cost, pos, direction in work:
            if (pos, direction) in vals and cost >= vals[pos, direction]:
                continue
            x, y = pos
            dx, dy = direction
            vals[pos, direction] = cost
            if (x + dx, y + dy) in room:
                work.append((cost + 1, (x + dx, y + dy), (-dx, -dy)))
            for new_dir, new_cost in steps[room[pos]][direction].items():
                work.append((cost + new_cost, pos, new_dir))
        return {
            this_dir: vals[pos_dir]
            for this_dir, pos_dir in doors.items()
            if this_dir != dir and pos_dir in vals
        }

    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    width = data["T"][0].width
    doors = {
        (dx, dy): ((width // 2 * (dx + 1), width // 2 * (dy + 1)), (dx, dy))
        for (dx, dy) in dirs
    }
    steps = {".": {dir: {other: 0 for other in dirs} for dir in dirs}}
    recursive = {
        label: {
            (x, y): tile
            for y, row in enumerate(room)
            for x, tile in enumerate(row)
            if tile != "#"
        }
        for label, (room, _) in data.items()
    }
    mundane = {
        label: {
            (x, y): tile
            for y, row in enumerate(room)
            for x, tile in enumerate(row)
            if tile != "#"
        }
        for label, (_, room) in data.items()
    }
    steps = {
        label: {dir: collapse_room(mundane[label], steps, doors, dir) for dir in dirs}
        for label in mundane
    }
    for _ in range(9):
        steps = {
            label: {
                dir: collapse_room(recursive[label], steps, doors, dir) for dir in dirs
            }
            for label in recursive
        }
    return steps["T"][-1, 0][1, 0]


aoc_helper.lazy_test(
    day=12,
    year=2026,
    parse=parse_raw,
    solution=part_one,
    test_data=(
        """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##""",
        19472200,
    ),
)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_two(data=data):
    return 0


aoc_helper.lazy_test(day=12, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=12, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=12, year=2026, solution=part_two, data=data)
