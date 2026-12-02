from typing import Callable


fmt_dict = { "cast_type": int }


def simulate_maze(instructions: list[int], transform: Callable[[int], int]) -> int:
    steps = 0
    n = len(instructions)
    curr = 0
    while 0 <= curr < n:
        steps += 1
        distance = instructions[curr]
        instructions[curr] = transform(distance)
        curr += distance
    return steps

def solve(data: list[int]) -> tuple[int, int]:
    ans1 = simulate_maze(data.copy(), lambda x: x + 1)
    ans2 = simulate_maze(data, lambda x: x + 1 if x < 3 else x - 1)
    return ans1, ans2
