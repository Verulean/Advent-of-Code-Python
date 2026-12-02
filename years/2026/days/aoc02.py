from collections import Counter


fmt_dict = { "sep": None }


color_key = { color: idx for idx, color in enumerate("roygbv") }

def get_distance(a: int, b: int) -> int:
    return (b - a) % 6 or 6

def solve(data: str) -> tuple[int, int]:
    program = [color_key[x] for x in data]
    # Part 1
    ans1 = 0
    curr_color = 0
    for next_color in program:
        ans1 += get_distance(curr_color, next_color)
        curr_color = next_color
    # Part 2
    ans2 = 0
    color_pool = Counter(program)
    curr_color = 0
    for next_color in (0, 5, 4, 3, 2, 1):
        n = color_pool[next_color]
        if n == 0:
            continue
        ans2 += get_distance(curr_color, next_color) + 6 * (n - 1)
        curr_color = next_color
    return ans1, ans2
