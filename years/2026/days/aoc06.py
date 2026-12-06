from collections import deque, defaultdict
from math import isqrt


LightID = int
Point2D = tuple[int, int]

def get_distance_map(start: LightID, connections: dict[LightID, set[LightID]]) -> dict[LightID, int]:
    dist = { start: 0 }
    q = deque([start])
    while q:
        light = q.popleft()
        for adj in connections[light]:
            if adj not in dist:
                dist[adj] = dist[light] + 1
                q.append(adj)
    return dist

def transform_point(point: Point2D, x_sign: int, y_sign: int, swap_axes: bool) -> Point2D:
    x, y = reversed(point) if swap_axes else point
    return x * x_sign, y * y_sign

def solve(data) -> tuple[LightID, str | None]:
    # Parse light connections
    connections: dict[LightID, set[LightID]] = defaultdict(set)
    for line in data:
        a, b = line.split("-")
        light = int(a)
        for other in map(int, b.split(",")):
            connections[light].add(other)
            connections[other].add(light)

    # Part 1
    lights = set(connections)
    while len(lights) > 1:
        to_remove = { light for light in lights if len(connections[light] & lights) < 4 }
        lights.difference_update(to_remove)
    ans1 = lights.pop()

    # Part 2
    corners = [light for light, others in connections.items() if len(others) == 2]
    corner1 = corners[0]
    dist_corner1 = get_distance_map(corner1, connections)
    # get another corner connected to `corner` by an edge
    corner2 = min(corners[1:], key = lambda c: dist_corner1[c])
    dist_corner2 = get_distance_map(corner2, connections)

    # calculate positions treating `corner1` as the origin and `corner2` as (N - 1, 0)
    N = isqrt(len(connections))
    rel_pos = {}
    for light in connections:
        x = (dist_corner1[light] - dist_corner2[light] + N - 1) // 2
        rel_pos[light] = (x, dist_corner1[light] - x)

    # find the transformation that puts 1/2/3 in the correct position
    abs_pos = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    }
    for x_sign in (1, -1):
        for y_sign in (1, -1):
            for swap_axes in (False, True):
                x1, y1 = transform_point(rel_pos[1], x_sign, y_sign, swap_axes)
                dx1, dy1 = abs_pos[1][0] - x1, abs_pos[1][1] - y1
                def get_abs_pos(light: LightID) -> Point2D:
                    x, y = transform_point(rel_pos[light], x_sign, y_sign, swap_axes)
                    return x + dx1, y + dy1
                if get_abs_pos(2) == abs_pos[2] and get_abs_pos(3) == abs_pos[3]:
                    x2026, y2026 = get_abs_pos(2026)
                    return ans1, f"{x2026},{y2026}"

    return ans1, None
