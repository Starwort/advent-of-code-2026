import re
from collections import Counter, defaultdict, deque
from itertools import groupby
from typing import Literal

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

raw = aoc_helper.fetch(7, 2026)


def parse_line(
    line: str,
) -> tuple[str, tuple[int, int] | tuple[int, int, str] | tuple[str, str]]:
    if match := re.match(r"([^ ]*) is at (\d+),(\d+)", line):
        return (match.group(1), (int(match.group(2)), int(match.group(3))))
    elif match := re.match(
        r"([^ ]*) is ((?:\+|-)\d+),((?:\+|-)\d+) from ([^ ]*)", line
    ):
        node = match.group(1)
        x, y = int(match.group(2)), int(match.group(3))
        ref = match.group(4)
        return (
            node,
            (x, y, ref),
        )
    elif match := re.match(r"([^ ]*) is between ([^ ]*) and ([^ ]*)", line):
        return (match.group(1), (match.group(2), match.group(3)))
    else:
        raise ValueError()


def parse_raw(raw: str):
    data = defaultdict(
        list,
        {
            k: list(v for _, v in vs)
            for k, vs in groupby(
                sorted(map(parse_line, raw.splitlines()), key=lambda i: i[0]),
                key=lambda i: i[0],
            )
            if not print(k)
        },
    )
    additional = defaultdict(list)
    for node, rules in data.items():
        for rule in rules:
            match rule:
                case (int(x), int(y), str(ref)):
                    additional[ref].append((-x, -y, node))
                case (str(a), str(b)):
                    additional[a].append((b, node, "extend"))
                    additional[b].append((a, node, "extend"))
    for k, v in additional.items():
        data[k].extend(v)
    return dict(data)


# def parse_raw(raw):
#     return list(map(parse_line, raw.splitlines()))


data = parse_raw(raw)

resolve_cache = {}


def resolve(name, pending: frozenset = frozenset()):
    if name in pending:
        raise ValueError(f"Attempted to recursively resolve {name}")
    pending |= {name}
    if name not in resolve_cache:
        for rule in data[name]:
            try:
                match rule:
                    case (int(x), int(y), str(ref)):
                        ox, oy = resolve(ref, pending)
                        resolve_cache[name] = (ox + x, oy + y)
                    case (int(x), int(y)):
                        resolve_cache[name] = (x, y)
                    case (str(a), str(b), "extend"):
                        x1, y1 = resolve(a, pending)
                        x2, y2 = resolve(b, pending)
                        dx = x2 - x1
                        dy = y2 - y1
                        resolve_cache[name] = (x2 + dx, y2 + dy)
                    case (str(a), str(b)):
                        x1, y1 = resolve(a, pending)
                        x2, y2 = resolve(b, pending)
                        resolve_cache[name] = ((x1 + x2) // 2, (y1 + y2) // 2)
                break
            except ValueError, KeyError:
                continue
        else:
            raise ValueError(f"{name} - found no valid rules")
    return resolve_cache[name]


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_one(data=data):
    x, y = resolve("SHOVEL")
    return f"{x},{y}"


aoc_helper.lazy_test(day=7, year=2026, parse=parse_raw, solution=part_one)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_two(data=data):
    import z3

    data = list(map(parse_line, raw.splitlines()))
    vars = {}

    def var(n):
        if n not in vars:
            vars[n] = z3.Real(n + "_x"), z3.Real(n + "_y")
        return vars[n]

    solver = z3.Solver()
    for name, rule in data:
        nx, ny = var(name)
        match rule:
            case (int(x), int(y), str(ref)):
                rx, ry = var(ref)
                solver.add(nx == rx + x, ny == ry + y)
            case (int(x), int(y)):
                solver.add(nx == x, ny == y)
            case (str(a), str(b)):
                ax, ay = var(a)
                bx, by = var(b)
                solver.add(2 * nx == ax + bx, 2 * ny == ay + by)

    if solver.check() != z3.sat:
        raise ValueError

    x, y = var("X")
    x = solver.model().eval(x)
    y = solver.model().eval(y)
    return f"{x},{y}"


aoc_helper.lazy_submit(day=7, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=7, year=2026, solution=part_two, data=data)
