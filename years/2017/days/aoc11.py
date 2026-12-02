from util import tadd


fmt_dict = { "sep": "," }


def get_offset(direction: str) -> tuple[int, int]:
    match direction:
        case "n":
            return (-2, 0)
        case "ne":
            return (-1, 1)
        case "se":
            return (1, 1)
        case "s":
            return (2, 0)
        case "sw":
            return (1, -1)
        case "nw":
            return (-1, -1)
        case _:
            return (0, 0)

def get_steps(position: tuple[int, int]) -> int:
    y, x = position
    return abs(y) + (abs(x) - abs(y)) // 2

def solve(data: list[str]):
    pos = (0, 0)
    ans2 = 0
    for direction in data:
        pos = tadd(pos, get_offset(direction))
        ans2 = max(ans2, get_steps(pos))
    ans1 = get_steps(pos)
    return ans1, ans2
