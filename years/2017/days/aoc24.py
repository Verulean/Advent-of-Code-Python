from collections import deque, defaultdict

from util import ints


fmt_dict = { "cast_type": ints }


def solve(data: list[list[int]]) -> tuple[int, int]:
    components = defaultdict(set)
    for input_ports, output_ports in data:
        components[input_ports].add(output_ports)
        components[output_ports].add(input_ports)

    ans1 = 0
    ans2 = (0, 0)
    q = deque([(0, 0, set())])
    while q:
        ports, strength, used_components = q.pop()
        ans1 = max(ans1, strength)
        ans2 = max(ans2, (len(used_components), strength))
        for output_ports in components[ports]:
            component = tuple(sorted([ports, output_ports]))
            if component in used_components:
                continue
            q.append((output_ports, strength + ports + output_ports, used_components | { component }))
    
    return ans1, ans2[1]
