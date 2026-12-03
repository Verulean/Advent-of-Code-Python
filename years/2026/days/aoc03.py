from util import grid_where


def solve(data: list[str]) -> tuple[int, int]:
    trees = grid_where(data, "#")
    orthogonal_sides = 0
    sides = 0
    tree_sequence = tuple(trees)
    for i, (x1, y1) in enumerate(tree_sequence):
        for x2, y2 in tree_sequence[i + 1:]:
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
