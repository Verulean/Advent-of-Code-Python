MultiRange = list[tuple[int, int]]

INFINITY = 10 ** 30

def parse_instruction(instr: str):
    inc, dec, cmp, x = None, None, None, None
    _, _, a, op, b, *cond = instr.split()
    if a == "acc":
        inc = int(b) if op == "+" else -int(b)
    else:
        dec = int(a)
    if cond:
        _, _, cmp, x = cond
        x = int(x)
    return inc, dec, cmp, x

def get_valid_range(cmp: str | None, x: int) -> tuple[int, int]:
    match cmp:
        case ">":
            return (x + 1, INFINITY)
        case "<":
            return (-INFINITY, x - 1)
        case _:
            return (-INFINITY, INFINITY)

def normalize(ranges: MultiRange) -> MultiRange:
    ranges = sorted((lo, hi) for lo, hi in ranges if lo <= hi)
    normalized_ranges = []
    prev_lo, prev_hi = None, None
    for lo, hi in ranges:
        if prev_hi is not None and lo <= prev_hi + 1:
            prev_hi = max(prev_hi, hi)
            normalized_ranges[-1] = (prev_lo, prev_hi)
        else:
            prev_lo, prev_hi = lo, hi
            normalized_ranges.append((lo, hi))
    return normalized_ranges

def intersect(ranges: MultiRange, bounds: tuple[int, int]) -> MultiRange:
    a, b = bounds
    return [(max(lo, a), min(hi, b)) for lo, hi in ranges]

def difference(ranges: MultiRange, bounds: tuple[int, int]) -> MultiRange:
    a, b = bounds
    diff = []
    for lo, hi in ranges:
        diff.append((lo, min(hi, a - 1)))
        diff.append((max(lo, b + 1), hi))
    return diff

def solve(data: list[str]) -> tuple[int, int]:
    prog = list(map(parse_instruction, data))

    # Part 1
    ans1 = 2026
    for inc, dec, cmp, x in prog:
        if cmp == ">" and ans1 <= x:
            continue
        if cmp == "<" and ans1 >= x:
            continue
        ans1 = ans1 + inc if inc is not None else dec - ans1

    # Part 2
    valid_inputs = [(2026, 2026)]
    for inc, dec, cmp, x in reversed(prog):
        r = get_valid_range(cmp, x)
        if inc is not None:
            transformed = [(lo - inc, hi - inc) for lo, hi in valid_inputs]
        else:
            transformed = [(dec - hi, dec - lo) for lo, hi in valid_inputs]
        valid_inputs = normalize(intersect(transformed, r) + difference(valid_inputs, r))
    ans2 = sum(hi - lo + 1 for lo, hi in valid_inputs)

    return ans1, ans2
