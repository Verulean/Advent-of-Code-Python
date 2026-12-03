fmt_dict = {
    "cast_type": int,
    "sep": None
}


def solve(data: int) -> tuple[int, int | None]:
    buffer = [0]
    pos = 0
    for n in range(1, 2018):
        pos = (pos + data) % n + 1
        buffer.insert(pos, n)
    ans1 = buffer[pos + 1]
    ans2 = None
    for n in range(2018, 50_000_001):
        pos = (pos + data) % n + 1
        if pos == 1:
            ans2 = n
    return ans1, ans2
