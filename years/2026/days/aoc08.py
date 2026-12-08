from math import isqrt


def get_letter(seed: str, pos: int) -> str:
    N = len(seed)
    while pos > N:
        added_letters = pos - N
        n = (isqrt(8 * added_letters + 1) - 1) // 2
        if n * (n + 1) // 2 < added_letters:
            n += 1
        prev_length = N + n * (n - 1) // 2
        i = pos - prev_length
        pos = 2 * n - i
    return seed[pos - 1]

def get_password(seed: str, start: int, length: int) -> str:
    return "".join(get_letter(seed, start + i) for i in range(length))

def solve(data: list[str]) -> tuple[str, str]:
    seed, start, length = (line.split(": ")[-1] for line in data)
    start, length = int(start), int(length)
    offset = 100000000000000
    return (
        get_password(seed, start, length),
        get_password(seed, start + offset, length)
    )
