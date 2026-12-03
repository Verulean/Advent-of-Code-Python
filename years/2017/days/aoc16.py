from collections import deque


fmt_dict = { "sep": "," }


def dance(positions: deque[str], programs: dict[str, int], moves: list[str]) -> str:
    for move in moves:
        match move[0]:
            case "s":
                x = int(move[1:])
                positions.rotate(x)
                programs = { c: i for i, c in enumerate(positions) }
            case "x":
                a, b = map(int, move[1:].split("/"))
                prog_a, prog_b = positions[a], positions[b]
                positions[a] = prog_b
                positions[b] = prog_a
                programs[prog_a] = b
                programs[prog_b] = a
            case "p":
                a, b = move[1:].split("/")
                position_a, position_b = programs[a], programs[b]
                programs[a] = position_b
                programs[b] = position_a
                positions[position_a] = b
                positions[position_b] = a
    return "".join(positions)

def solve(data: list[str]) -> tuple[str, str]:
    START = [chr(ord("a") + i) for i in range(16)]
    positions = deque(START)
    programs = { c: i for i, c in enumerate(START) }
    first_dance = dance(positions, programs, data)
    seen = {
        "".join(START): 0,
        first_dance: 1
    }
    i = 1
    while True:
        key = dance(positions, programs, data)
        i += 1
        if key in seen:
            cycle_length = i - seen[key]
            remainder = 1_000_000_000 % cycle_length
            rev_seen = { v: k for k, v in seen.items() }
            return first_dance, rev_seen[remainder]
        else:
            seen[key] = i
