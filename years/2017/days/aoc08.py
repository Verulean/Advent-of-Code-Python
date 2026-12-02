from collections import defaultdict
from operator import eq, ge, gt, le, lt, ne
from typing import Any, Callable


def get_operator(op: str) -> Callable[[Any, Any], bool]:
    match op:
        case "==":
            return eq
        case ">=":
            return ge
        case ">":
            return gt
        case "<=":
            return le
        case "<":
            return lt
        case "!=":
            return ne
    return lambda a, b: True

def parse_instruction(instruction: str) -> tuple[str, int, Callable[[dict[str, int]], bool]]:
    instr, cond = instruction.split(" if ")

    # Instruction
    reg, direction, offset = instr.split()
    offset = int(offset)
    delta = -offset if direction == "dec" else offset

    # Condition
    cond_reg, op, val = cond.split()
    val = int(val)
    operator = get_operator(op)
    cond_func = lambda registers: operator(registers[cond_reg], val)

    return reg, delta, cond_func

fmt_dict = { "cast_type": parse_instruction }

def solve(data: list[tuple[str, int, Callable[[dict[str, int]], bool]]]) -> tuple[int, int]:
    registers = defaultdict(int)
    ans2 = 0
    for register, offset, condition in data:
        if condition(registers):
            registers[register] += offset
            ans2 = max(ans2, registers[register])
    return max(registers.values()), ans2
