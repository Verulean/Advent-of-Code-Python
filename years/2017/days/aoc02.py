from util import ints


fmt_dict = { "cast_type": ints }


def get_even_division(row: list[int]) -> int:
    for i, a in enumerate(row):
        for b in row[i + 1:]:
            q, r = divmod(a, b)
            if not r:
                return q
            q, r = divmod(b, a)
            if not r:
                return q
    return 0

def solve(data: list[list[int]]) -> tuple[int, int]:
    checksum = sum(max(row) - min(row) for row in data)
    result_sum = sum(map(get_even_division, data))
    return checksum, result_sum
