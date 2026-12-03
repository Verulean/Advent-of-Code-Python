from collections import deque, defaultdict


class Program:
    def __init__(self, instructions: list[str], p: int = 0, other: Program | None = None):
        self.__instructions = instructions
        self.__size = len(instructions)
        self.__registers = defaultdict(int)
        self.__registers["p"] = p
        self.other = other
        self.__index = 0
        self.__buffer = deque()
        self.__is_running = False
        # Outputs
        self.__received_value = None
        self.__values_sent = 0

    @property
    def received_value(self) -> int | None:
        return self.__received_value

    @property
    def values_sent(self) -> int:
        return self.__values_sent

    def get_buffer_value(self) -> int | None:
        if self.__buffer:
            return self.__buffer.popleft()
        return None

    def __get_value(self, value: str) -> int:
        try:
            return int(value)
        except ValueError:
            return self.__registers[value]

    def run(self):
        if self.__is_running:
            return
        self.__is_running = True
        while self.__index < self.__size:
            instr = self.__instructions[self.__index].split()
            match instr[0]:
                case "snd":
                    self.__buffer.append(self.__get_value(instr[1]))
                    self.__values_sent += 1
                    if self.other:
                        self.other.run()
                case "set":
                    self.__registers[instr[1]] = self.__get_value(instr[2])
                case "add":
                    self.__registers[instr[1]] += self.__get_value(instr[2])
                case "mul":
                    self.__registers[instr[1]] *= self.__get_value(instr[2])
                case "mod":
                    self.__registers[instr[1]] %= self.__get_value(instr[2])
                case "rcv":
                    if self.other is None:
                        x = self.__get_value(instr[1])
                        if x != 0:
                            self.__received_value = self.__buffer.pop()
                            self.__is_running = False
                            return
                    else:
                        buffer_value = self.other.get_buffer_value()
                        if buffer_value is None:
                            self.other.run()
                            buffer_value = self.other.get_buffer_value()
                            if buffer_value is None:
                                self.__is_running = False
                                return
                        self.__registers[instr[1]] = buffer_value
                case "jgz":
                    x = self.__get_value(instr[1])
                    y = self.__get_value(instr[2])
                    if x > 0:
                        self.__index += y
                        continue
            self.__index += 1
        self.__is_running = False

def solve(data: list[str]) -> tuple[int | None, int]:
    program = Program(data)

    # Part 1
    program.run()

    # Part 2
    program0 = Program(data)
    program1 = Program(data, p=1)
    program0.other = program1
    program1.other = program0
    program0.run()
    program1.run()

    return program.received_value, program1.values_sent
