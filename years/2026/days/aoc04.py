def get_min_instructions(barcode: str) -> int:
    n = len(barcode)
    for d in range(1, n):
        if all(len({ barcode[i] for i in range(start_index, n, d) } - { "?" }) <= 1 for start_index in range(d)):
            return d
    return n

def solve(data: list[str]) -> tuple[int, int]:
    return sum(map(get_min_instructions, data)), get_min_instructions("".join(data))
