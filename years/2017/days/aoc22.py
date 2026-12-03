from util import grid_where


def solve(data: list[str]) -> tuple[int, int]:
    infected = grid_where(data, "#")
    node_status = { p: 2 for p in infected }
    m, n = len(data), len(data[0])

    # Part 1
    ans1 = 0
    x, y = m // 2, n // 2
    dx, dy = -1, 0
    for _ in range(10_000):
        pos = (x, y)
        if pos in infected:
            dx, dy = dy, -dx
            infected.remove(pos)
        else:
            dx, dy = -dy, dx
            infected.add(pos)
            ans1 += 1
        x, y = x + dx, y + dy

    # Part 2
    ans2 = 0
    x, y = m // 2, n // 2
    dx, dy = -1, 0
    for _ in range(10_000_000):
        pos = (x, y)
        curr_status = node_status.get(pos)
        match curr_status:
            case 1: # weakened
                node_status[pos] = 2
                ans2 += 1
            case 2: # infected
                dx, dy = dy, -dx
                node_status[pos] = 3
            case 3: # flagged
                dx, dy = -dx, -dy
                del node_status[pos]
            case None: # clean
                dx, dy = -dy, dx
                node_status[pos] = 1
        x, y = x + dx, y + dy

    return ans1, ans2
