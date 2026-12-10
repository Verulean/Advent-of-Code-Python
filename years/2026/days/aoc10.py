from collections import deque

import heapq

from util import D4


fmt_dict = {
    "cast_type": str.split,
    "sep": "\n\n"
}


Point2D = tuple[int, int]
DistanceMap = dict[Point2D, int]

def get_distance_map(shelters: list[Point2D], walls: set[Point2D]) -> DistanceMap:
    dist = {}
    for start in shelters:
        dist[start] = 0
        q = deque([start])
        while q:
            i, j = q.popleft()
            for di, dj in D4:
                adj = (i + di, j + dj)
                if adj not in dist and adj not in walls:
                    dist[adj] = dist[(i, j)] + 1
                    q.append(adj)
    return dist

def get_independent_length(robots: list[Point2D], dist: DistanceMap) -> int:
    return sum(dist[r] for r in robots)

def get_simultaneous_length(robots: list[Point2D], shelters: list[Point2D], dist: DistanceMap) -> int:
    def h(state: tuple[Point2D]):
        return max(dist[robot] for robot in state)

    start = tuple(robots)
    end = tuple(shelters)
    best = {start: 0}
    q = [(h(start), 0, start)]
    while q:
        _, g, state = heapq.heappop(q)
        if state == end:
            return g
        if g > best.get(state, 1e100):
            continue
        for di, dj in D4:
            new_state = []
            for i, j in state:
                moved = (i + di, j + dj)
                new_state.append(moved if moved in dist else (i, j))
            new_state = tuple(new_state)
            new_g = g + 1
            if new_g < best.get(new_state, 1e100):
                best[new_state] = new_g
                heapq.heappush(q, (new_g + h(new_state), new_g, new_state))
    return 1

def solve(data: list[list[str]]) -> tuple[int, int]:
    ans1 = ans2 = 1
    for region in data:
        robots = []
        shelters = []
        walls = set()
        for i, row in enumerate(region):
            for j, c in enumerate(row):
                match c:
                    case "@":
                        robots.append((i, j))
                    case "S":
                        shelters.append((i, j))
                    case "#":
                        walls.add((i, j))
        dist = get_distance_map(shelters, walls)
        ans1 *= get_independent_length(robots, dist)
        ans2 *= get_simultaneous_length(robots, shelters, dist)
    return ans1, ans2
