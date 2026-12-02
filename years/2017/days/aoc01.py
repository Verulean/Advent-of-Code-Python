import numpy as np


fmt_dict = { "sep": None }


def count_matching(array: np.ndarray, offset: int) -> int:
    return np.sum(np.where(array == np.roll(array, offset), array, 0))

def solve(data: str) -> tuple[int, int]:
    digits = np.array([int(d) for d in data])
    return count_matching(digits, 1), count_matching(digits, digits.size // 2)
