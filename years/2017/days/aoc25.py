from collections import defaultdict


fmt_dict = { "sep": "\n\n" }

State = str
LogicMap = dict[State, tuple[tuple[int, int, State], tuple[int, int, State]]]

def get_case(lines: list[str]) -> tuple[int, int, State]:
    new_value = int(lines[0][-2])
    offset = 1 if lines[1].split()[-1] == "right." else -1
    new_state = lines[2][-2]
    return new_value, offset, new_state

def parse_input(data: list[str]) -> tuple[State, int, LogicMap]:
    intro = data[0].split("\n")
    starting_state = intro[0][-2]
    steps = int(intro[1].split()[-2])

    logic_map: LogicMap = {}
    for state_block in data[1:]:
        lines = state_block.split("\n")
        logic_map[lines[0][-2]] = (
            get_case(lines[2:5]),
            get_case(lines[6:9])
        )

    return starting_state, steps, logic_map

def solve(data: list[str]) -> int:
    state, steps, logic_map = parse_input(data)
    tape = defaultdict(int)
    position = 0

    for _ in range(steps):
        tape[position], offset, state = logic_map[state][tape[position]]
        position += offset
    
    return sum(tape.values())
