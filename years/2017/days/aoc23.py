def is_prime(n: int) -> bool:
    for d in range(2, int(n ** 0.5)):
        if n % d == 0:
            return False
    return True

def solve(data: list[str]) -> tuple[int, int]:
    # Part 1
    registers = { register: 0 for register in "abcdefgh" }

    def get_value(s: str) -> int:
        try:
            return int(s)
        except ValueError:
            return registers[s]

    mul_instructions = 0
    n = len(data)
    i = 0
    while i < n:
        instr = data[i].split()
        match instr[0]:
            case "set":
                registers[instr[1]] = get_value(instr[2])
            case "sub":
                registers[instr[1]] -= get_value(instr[2])
            case "mul":
                registers[instr[1]] *= get_value(instr[2])
                mul_instructions += 1
            case "jnz":
                if get_value(instr[1]) != 0:
                    i += get_value(instr[2])
                    continue
        i += 1

    # Part 2
    b = int(data[0].split()[-1])
    h = sum(1 for n in range(100_000 + 100 * b, 117_000 + 100 * b + 1, 17) if not is_prime(n))

    return mul_instructions, h
