fmt_dict = { "sep": None }


def solve(data: str) -> tuple[int, int]:
    is_canceled = False
    is_garbage = False
    depth = 0
    group_score = 0
    garbage_size = 0
    for c in data:
        if is_canceled:
            is_canceled = False
            continue
        match c, is_garbage:
            case "!", _:
                is_canceled = True
            case "<", False:
                is_garbage = True
            case ">", True:
                is_garbage = False
            case _, True:
                garbage_size += 1
            case "{", False:
                depth += 1
                group_score += depth
            case "}", False:
                depth -= 1
    return group_score, garbage_size
