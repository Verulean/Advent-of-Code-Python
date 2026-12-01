from collections import Counter
from math import prod


fmt_dict = { "cast_type": int }


def solve(container_ids: list[int]) -> tuple[int, int]:
    sorted_ids = [container_id for container_id, _ in Counter(container_ids).most_common()]
    return prod(sorted_ids[:3]), prod(sorted_ids[-3:])
