from collections import defaultdict


def get_weight(graph: dict[str, set[str]], weights: dict[str, int], accumulated_weights: dict[str, int], node: str) -> int:
    if node not in accumulated_weights:
        weight = weights[node]
        dests = graph.get(node, [])
        accumulated_weights[node] = weight + sum(get_weight(graph, weights, accumulated_weights, dest) for dest in dests)
    return accumulated_weights[node]

def solve(data: list[str]) -> tuple[str, int]:
    graph: dict[str, set[str]] = {}
    weights: dict[str, int] = {}
    destinations: set[str] = set()
    for line in data:
        a, *b = line.split(" -> ")
        source, weight = a.split()
        weight = int(weight[1:-1])
        weights[source] = weight
        if b:
            dests = set(b[0].split(", "))
            graph[source] = dests
            destinations.update(dests)
    root = (set(graph) - destinations).pop()
    accumulated_weights = {}
    unbalanced_nodes = {}
    for source, dests in graph.items():
        weight_nodes = defaultdict(list)
        for dest in dests:
            weight_nodes[get_weight(graph, weights, accumulated_weights, dest)].append(dest)
        if len(weight_nodes) != 1:
            expected_weight = None
            incorrect_weight = None
            incorrect_node = None
            for wt, ds in weight_nodes.items():
                if len(ds) == 1:
                    incorrect_weight = wt
                    incorrect_node = ds[0]
                else:
                    expected_weight = wt
            if expected_weight is None or incorrect_weight is None or incorrect_node is None:
                continue
            unbalanced_nodes[source] = incorrect_node, incorrect_weight - expected_weight
    while len(unbalanced_nodes) > 1:
        for source, (dest, _) in list(unbalanced_nodes.items()):
            if dest in unbalanced_nodes:
                del unbalanced_nodes[source]
                break
    incorrect_node, weight_offset = unbalanced_nodes.popitem()[1]
    correct_weight = weights[incorrect_node] - weight_offset
    return root, correct_weight
