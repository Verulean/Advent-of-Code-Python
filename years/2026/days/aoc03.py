from itertools import combinations

from util import grid_where


def solve(data: list[str]) -> tuple[int, int]:
    trees = grid_where(data, "#")
    orthogonal_sides = 0
    sides = 0
    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx = x2 - x1
        dy = y2 - y1
        is_orthogonal = dx == 0 or dy == 0
        if (x1 - dy, y1 + dx) in trees and (x2 - dy, y2 + dx) in trees:
            sides += 1
            if is_orthogonal:
                orthogonal_sides += 1
        if (x1 + dy, y1 - dx) in trees and (x2 + dy, y2 - dx) in trees:
            sides += 1
            if is_orthogonal:
                orthogonal_sides += 1
    return orthogonal_sides // 4, sides // 4
