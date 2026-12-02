from util import is_unique


fmt_dict = { "cast_type": str.split }


def solve(data: list[list[str]]) -> tuple[int, int]:
    ans1 = ans2 = 0
    for passphrase in data:
        if is_unique(passphrase):
            ans1 += 1
        if is_unique(["".join(sorted(word)) for word in passphrase]):
            ans2 += 1
    return ans1, ans2
