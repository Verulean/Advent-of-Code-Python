def parse_line(line: str) -> tuple[int, int, int]:
    depth, rng = map(int, line.split(": "))
    return depth, rng, 2 * (rng - 1)

fmt_dict = { "cast_type": parse_line }

def get_severity(scanners: list[tuple[int, int, int]]) -> int:
    severity = 0
    for depth, rng, cycle_time in scanners:
        if depth % cycle_time == 0:
            severity += depth * rng
    return severity

def check_scanners(scanners: list[tuple[int, int, int]], delay: int) -> bool:
    for depth, _, cycle_time in scanners:
        t = depth + delay
        if t % cycle_time == 0:
            return True
    return False

def solve(data: list[tuple[int, int, int]]) -> tuple[int, int]:
    ans1 = get_severity(data)
    ans2 = 0
    while check_scanners(data, ans2):
        ans2 += 1
    return ans1, ans2
