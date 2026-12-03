from util import ints


fmt_dict = { "sep": None }


def simulate_knotting(size: int, lengths: list[int], cycles: int = 1) -> list[int]:
    knot_hash = list(range(size))
    pos = 0
    skip_size = 0
    for _ in range(cycles):
        for length in lengths:
            for i in range(length // 2):
                idx_a = (pos + i) % size
                idx_b = (pos + length - i - 1) % size
                knot_hash[idx_a], knot_hash[idx_b] = knot_hash[idx_b], knot_hash[idx_a]
            pos = (pos + length + skip_size) % size
            skip_size += 1
    return knot_hash

def densify(numbers: list[int]) -> int:
    ret = 0
    for n in numbers:
        ret ^= n
    return ret

def solve(data: str) -> tuple[int, str]:
    n = 256

    # Part 1
    lengths = ints(data)
    knots = simulate_knotting(n, lengths)
    ans1 = knots[0] * knots[1]
    
    # Part 2
    lengths = list(map(ord, data))
    lengths.extend([17, 31, 73, 47, 23])
    sparse_hash = simulate_knotting(n, lengths, 64)
    dense_hash = [densify(sparse_hash[16 * block:16 * (block + 1)]) for block in range(16)]
    knot_hash = "".join(hex(n)[2:].rjust(2, "0") for n in dense_hash)

    return ans1, knot_hash
