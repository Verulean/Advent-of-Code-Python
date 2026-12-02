from collections import deque


def find_group(graph: dict[str, set[str]], start: str) -> set[str]:
    group = set()
    q = deque()
    q.append(start)
    while q:
        node = q.pop()
        if node in group:
            continue
        group.add(node)
        for dest in graph[node]:
            q.append(dest)
    return group

def solve(data):
    graph = {}
    for line in data:
        source, dests = line.split(" <-> ")
        dests = set(dests.split(", "))
        graph[source] = dests
    # Part 1
    zero_group = find_group(graph, "0")
    ans1 = len(zero_group)
    # Part 2
    ans2 = 1
    seeds = set(graph) - zero_group
    while seeds:
        start = seeds.pop()
        group = find_group(graph, start)
        seeds -= group
        ans2 += 1
    return ans1, ans2
