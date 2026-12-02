from util import NORTH, EAST, D8, tadd, rotate_direction


fmt_dict = {
    "cast_type": int,
    "sep": None
}


def solve(data: int) -> tuple[int, int]:
    # Part 1
    size = int(data ** 0.5)
    if size % 2 == 0:
        size -= 1
    distance = data - size ** 2
    # calculate wrapping offset
    edge_distance = distance % (size + 1)
    ans1 = size + 1 - edge_distance if edge_distance < (size + 1) // 2 else edge_distance

    # Part 2
    tile_values = { (0, 0): 1 }
    curr = (0, 0)
    facing = EAST
    check = NORTH
    while True:
        curr = tadd(curr, facing)
        if tadd(curr, check) not in tile_values:
            facing, check = check, rotate_direction(check, -90)
        value = sum(
            tile_values.get(tadd(curr, offset), 0) for offset in D8
        )
        if value > data:
            return ans1, value
        tile_values[curr] = value
