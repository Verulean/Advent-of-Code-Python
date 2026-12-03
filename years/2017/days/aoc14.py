from collections import deque
from util import D4, tadd


fmt_dict = { "sep": None }

HASH_SIZE = 256

def simulate_knotting(lengths: list[int]) -> list[int]:
    knot_hash = list(range(HASH_SIZE))
    pos = 0
    skip_size = 0
    for _ in range(64):
        for length in lengths:
            for i in range(length // 2):
                idx_a = (pos + i) % HASH_SIZE
                idx_b = (pos + length - i - 1) % HASH_SIZE
                knot_hash[idx_a], knot_hash[idx_b] = knot_hash[idx_b], knot_hash[idx_a]
            pos = (pos + length + skip_size) % HASH_SIZE
            skip_size += 1
    return knot_hash

def densify(numbers: list[int]) -> int:
    ret = 0
    for n in numbers:
        ret ^= n
    return ret

def get_knot_hash(key: str) -> str:
    lengths = list(map(ord, key))
    lengths.extend([17, 31, 73, 47, 23])
    sparse_hash = simulate_knotting(lengths)
    dense_hash = [densify(sparse_hash[16 * i:16 * (i + 1)]) for i in range(16)]
    knot_hash = "".join(bin(n)[2:].rjust(8, "0") for n in dense_hash)
    return knot_hash

def flood_region(used_positions: set[tuple[int, int]], start: tuple[int, int]) -> set[tuple[int, int]]:
    region = set()
    q = deque()
    q.append(start)
    while q:
        node = q.pop()
        if node in region:
            continue
        region.add(node)
        for d in D4:
            neighbor = tadd(node, d)
            if neighbor in used_positions:
                q.append(neighbor)
    return region

def solve(data: str) -> tuple[int, int]:
    used_positions = set()
    ans1 = 0
    for i in range(128):
        knot_hash = get_knot_hash(f"{data}-{i}")
        ans1 += knot_hash.count("1")
        for j, c in enumerate(knot_hash):
            if c == "1":
                used_positions.add((i, j))
    ans2 = 0
    seeds = used_positions.copy()
    while seeds:
        seeds -= flood_region(used_positions, seeds.pop())
        ans2 += 1
    return ans1, ans2
