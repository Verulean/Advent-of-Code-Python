from util import ints


fmt_dict = {
    "cast_type": ints,
    "sep": None,
    "test": True,
}

def generator_a(n: int) -> int:
    return (n * 16807) % 2147483647

def generator_b(n: int) -> int:
    return (n * 48271) % 2147483647

def judge(a: int, b: int) -> bool:
    return (a & 65535) == (b & 65535)

def solve(data: list[int]):
    A, B = data
    # Part 1
    a, b = A, B
    ans1 = 0
    for _ in range(40_000_000):
        a = generator_a(a)
        b = generator_b(b)
        if judge(a, b):
            ans1 += 1
    # Part 2
    a, b = A, B
    ans2 = 0
    for _ in range(5_000_000):
        a = generator_a(a)
        while a & 3:
            a = generator_a(a)
        b = generator_b(b)
        while b & 7:
            b = generator_b(b)
        if judge(a, b):
            ans2 += 1
    return ans1, ans2
