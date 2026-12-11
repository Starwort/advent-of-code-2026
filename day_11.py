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

raw = aoc_helper.fetch(11, 2026)


def parse_instruction(instruction: str):
    instruction = instruction.removeprefix("acc = ")
    main, *condition = instruction.split(" if acc ")
    parts = main.split()
    if parts[1] == "+":
        opc, opv = "+", int(parts[2])
    else:
        opc, opv = "-", int(parts[0])
    if condition:
        sign, val = condition[0].split()
        val = int(val)
    else:
        sign = "*"
        val = 0
    return opc, opv, sign, val


def parse_raw(raw: str):
    return list(raw.splitlines()).mapped(parse_instruction)


data = parse_raw(raw)


def apply_op(v, opc, opv):
    if opc == "+":
        v += opv
    else:
        v = opv - v
    return v


def inv_op(lo, hi, opc, opv):
    if opc == "+":
        lo -= opv
        hi -= opv
    else:
        lo, hi = opv - hi, opv - lo
    return lo, hi


def op_range(lo, hi, opc, opv):
    if opc == "+":
        lo += opv
        hi += opv
    else:
        lo, hi = opv - hi, opv - lo
    return lo, hi


def run_program(data, acc):
    for opcode, operand, cond_type, cond_val in data:
        if (
            cond_type == ">"
            and acc > cond_val
            or cond_type == "<"
            and acc < cond_val
            or cond_type == "*"
        ):
            acc = apply_op(acc, opcode, operand)
    return acc


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_one(data=data):
    return run_program(data, 2026)


aoc_helper.lazy_test(day=11, year=2026, parse=parse_raw, solution=part_one)


# providing this default is somewhat of a hack - there isn't any other way to
# force type inference to happen, AFAIK - but this won't work with standard
# collections (list, set, dict, tuple)
def part_two(data=data):
    # import z3

    # solver = z3.Solver()
    # vals = [z3.Int("acc")]
    # for opc, opv, cond, comp in data:
    #     next = apply_op(vals[-1], opc, opv)
    #     match cond:
    #         case "<":
    #             cond = vals[-1] < comp
    #         case ">":
    #             cond = vals[-1] > comp
    #         case "*":
    #             cond = z3.BoolVal(True)
    #     vals.append(z3.Int(f"acc{len(vals)}"))
    #     solver.add(
    #         z3.Or(
    #             z3.And(cond, vals[-1] == next),
    #             z3.And(z3.Not(cond), vals[-1] == vals[-2]),
    #         )
    #     )
    # solver.add(vals[-1] == 2026)
    # possible = set()
    # while solver.check() == z3.sat:
    #     # print("sat", solver.model())
    #     acc = solver.model().eval(vals[0], model_completion=True)
    #     possible.add(acc)
    #     solver.add(vals[0] != acc)
    # return len(possible)

    # def recursive_solve(acc, i):
    #     if i == 0:
    #         yield acc
    #         return
    #     i -= 1
    #     opcode, operand, cond_type, cond_val = data[i]
    #     match opcode:
    #         case "+":
    #             prev = acc - operand
    #         case "-":
    #             prev = operand - acc
    #     match cond_type:
    #         case "<":
    #             if prev < cond_val:
    #                 yield from recursive_solve(prev, i)
    #             yield from recursive_solve(acc, i)
    #         case ">":
    #             if prev > cond_val:
    #                 yield from recursive_solve(prev, i)
    #             yield from recursive_solve(acc, i)
    #         case "*":
    #             yield from recursive_solve(prev, i)

    # return len(
    #     {i for i in recursive_solve(2026, len(data)) if run_program(data, i) == 2026}
    # )

    # acc_ranges = {(2026, 2026)}
    # for opc, opv, ctype, cval in data[::-1]:
    #     match ctype:
    #         case "<":
    #             next = []
    #             for lo, hi in acc_ranges:
    #                 plo, phi = inv_op(lo, hi, opc, opv)
    #                 if phi < cval:
    #                     # op would always happen
    #                     next.append((plo, phi))
    #                     next.append((lo, hi))
    #                 elif plo >= cval:
    #                     # op would never happen
    #                     next.append((lo, hi))
    #                 else:
    #                     # op happens from plo to cval-1, but not from cval to phi
    #                     # intersect [cval,phi] with [lo,hi] to determine what could have existed
    #                     next.append((plo, cval - 1))
    #                     # lo = max(lo, cval)
    #                     # hi = min(hi, phi)
    #                     next.append((lo, hi))
    #             acc_ranges = set(next)
    #         case ">":
    #             next = []
    #             for lo, hi in acc_ranges:
    #                 plo, phi = inv_op(lo, hi, opc, opv)
    #                 if plo > cval:
    #                     # op would always happen
    #                     next.append((plo, phi))
    #                     next.append((lo, hi))
    #                 elif phi <= cval:
    #                     # op would never happen
    #                     next.append((lo, hi))
    #                 else:
    #                     # op happens from cval+1 to phi, but not from plo to cval
    #                     # intersect [plo,cval] with [lo,hi] to determine what could have existed
    #                     next.append((cval + 1, phi))
    #                     # lo = max(lo, plo)
    #                     # hi = min(hi, cval)
    #                     next.append((lo, hi))
    #             acc_ranges = set(next)
    #         case "*":
    #             acc_ranges = {inv_op(lo, hi, opc, opv) for lo, hi in acc_ranges}
    # print(acc_ranges)
    # acc_ranges = [(lo, hi) for lo, hi in acc_ranges if lo <= 2026 <= hi]
    # print(acc_ranges)
    # return len(acc_ranges)

    # import z3

    # acc = z3.Int("acc")

    # def solve(expr, min, max, i):
    #     if i >= len(data):
    #         solver = z3.Solver()
    #         solver.add(expr == 2026)
    #         while solver.check() == z3.sat:
    #             val = solver.model().eval(acc, model_completion=True)
    #             yield val
    #             solver.add(acc != val)
    #         return
    #     opc, opv, ctype, cval = data[i]
    #     next = apply_op(expr, opc, opv)
    #     nmin = apply_op(min, opc, opv)
    #     nmax = apply_op(max, opc, opv)
    #     if nmin > nmax:
    #         nmin, nmax = nmax, nmin
    #     match ctype:
    #         case ">":
    #             if min > cval:
    #                 yield from solve(next, nmin, nmax, i + 1)
    #             elif max <= cval:
    #                 yield from solve(expr, min, max, i + 1)
    #             else:
    #                 # cut the range in half
    #                 lmin, lmax = min, cval
    #                 hmin, hmax = apply_op(cval + 1, opc, opv), apply_op(max, opc, opv)
    #                 if hmin > hmax:
    #                     hmin, hmax = hmax, hmin
    #                 yield from solve(expr, lmin, lmax, i + 1)
    #                 yield from solve(next, hmin, hmax, i + 1)
    #         case "<":
    #             if min >= cval:
    #                 yield from solve(expr, min, max, i + 1)
    #             elif max < cval:
    #                 yield from solve(next, nmin, nmax, i + 1)
    #             else:
    #                 # cut the range in half
    #                 lmin, lmax = apply_op(min, opc, opv), apply_op(cval - 1, opc, opv)
    #                 hmin, hmax = cval, max
    #                 if lmin > lmax:
    #                     lmin, lmax = lmax, lmin
    #                 yield from solve(next, lmin, lmax, i + 1)
    #                 yield from solve(expr, hmin, hmax, i + 1)
    #         case "*":
    #             yield from solve(next, nmin, nmax, i + 1)

    # return len(set(solve(acc, -float("inf"), float("inf"), 0)))

    acc_ranges = {(-float("inf"), float("inf")): 1}
    for opc, opv, ctype, cval in data:
        next_ranges = []
        match ctype:
            case ">":
                for (lo, hi), count in acc_ranges.items():
                    nlo, nhi = op_range(lo, hi, opc, opv)
                    if lo > cval:
                        next_ranges.append((nlo, nhi, count))
                    elif hi <= cval:
                        next_ranges.append((lo, hi, count))
                    else:
                        # cut the range in half
                        next_ranges.append((lo, cval, count))
                        next_ranges.append((*op_range(cval + 1, hi, opc, opv), count))
            case "<":
                for (lo, hi), count in acc_ranges.items():
                    nlo, nhi = op_range(lo, hi, opc, opv)
                    if hi < cval:
                        next_ranges.append((nlo, nhi, count))
                    elif lo >= cval:
                        next_ranges.append((lo, hi, count))
                    else:
                        # cut the range in half
                        next_ranges.append((*op_range(lo, cval - 1, opc, opv), count))
                        next_ranges.append((cval, hi, count))
            case "*":
                next_ranges = [
                    (*op_range(lo, hi, opc, opv), count)
                    for (lo, hi), count in acc_ranges.items()
                ]
        acc_ranges.clear()
        while next_ranges:
            (lo, hi, count), *next_ranges = next_ranges
            for i, (olo, ohi, ocount) in enumerate(next_ranges):
                if (
                    lo > ohi
                    or hi < olo
                    or float("inf") in (lo, olo)
                    or -float("inf") in (hi, ohi)
                ):
                    # They don't intersect, don't do anything
                    continue
                match (lo <= olo, hi >= ohi):
                    case (False, False):
                        # This range is contained within the other one. Cut it
                        # into three and consume the middle one
                        hlo, hhi = olo, lo - 1  # always valid because olo < lo
                        next_ranges.append((hlo, hhi, ocount))
                        tlo, thi = hi + 1, ohi  # always valid because hi < ohi
                        # we can't delete the current item (because then we'll
                        # skip one) so overwrite it instead
                        next_ranges[i] = (tlo, thi, ocount)
                        # Consume the middle range
                        count += ocount
                    case (True, True):
                        # The inverse of the previous
                        hlo, hhi = lo, olo - 1
                        if hlo <= hhi:
                            next_ranges.append((hlo, hhi, count))
                        tlo, thi = ohi + 1, hi
                        if tlo <= thi:
                            next_ranges.append((tlo, thi, count))
                        # we can't delete the current item (because then we'll
                        # skip one) so overwrite it instead. The middle range is
                        # always valid, so set it to that
                        next_ranges[i] = (olo, ohi, count + ocount)
                        # Blank this range to avoid double counting
                        lo = olo
                        hi = ohi
                        count = 0
                    case (False, True):
                        # This intersects with the other range at the end
                        tlo, thi = ohi + 1, hi
                        if thi >= tlo:
                            next_ranges.append((tlo, thi, count))
                        # Lop our own tail off
                        hi = ohi
                        # Lop the other's tail off and add it to us
                        next_ranges[i] = (olo, lo - 1, ocount)
                        count += ocount
                    case (True, False):
                        # The inverse of the previous
                        hlo, hhi = lo, olo - 1
                        if hhi >= hlo:
                            next_ranges.append((hlo, hhi, count))
                        # Lop our own head off
                        lo = olo
                        # Lop the other's head off and add it to us
                        next_ranges[i] = (hi + 1, ohi, ocount)
                        count += ocount
            acc_ranges[lo, hi] = count
    # candidate_ranges = [
    #     (offset, lo + offset, hi + offset)
    #     for offset, lo, hi in possible_acc_offsets
    # ]
    valid_ranges = [
        (lo, hi, count) for (lo, hi), count in acc_ranges.items() if lo <= 2026 <= hi
    ]
    # values = {2026 - offset for offset, _, _ in valid_ranges}
    return sum(count for _, _, count in valid_ranges)


aoc_helper.lazy_test(day=11, year=2026, parse=parse_raw, solution=part_two)

aoc_helper.lazy_submit(day=11, year=2026, solution=part_one, data=data)
aoc_helper.lazy_submit(day=11, year=2026, solution=part_two, data=data)
