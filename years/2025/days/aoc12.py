from util import ints


fmt_dict = { "sep": "\n\n" }

def solve(data):
    dimensions = []
    for present in data[:-1]:
        lines = present.split()[1:]
        x, y = len(lines), len(lines[0])
        dimensions.append((x, y))
    assert len(set(dimensions)) == 1

    ret = 0
    for arrangement in data[-1].split("\n"):
        width, height, *counts = ints(arrangement)
        max_capacity = (width // x) * (height // y)
        if max_capacity >= sum(counts):
            ret += 1
    return ret
