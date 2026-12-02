fmt_dict = {
    "cast_type": int,
    "sep": "\t"
}


def redistribute(memory_banks: tuple[int, ...]) -> tuple[int, ...]:
    # Find maximum index
    max_blocks = 0
    max_index = None
    for i, n in enumerate(memory_banks):
        if n > max_blocks:
            max_blocks = n
            max_index = i
    if max_index is None:
        return memory_banks
    # Redistribute blocks
    mutable_banks = list(memory_banks)
    mutable_banks[max_index] = 0
    i = max_index
    for _ in range(max_blocks):
        i = (i + 1) % len(memory_banks)
        mutable_banks[i] += 1
    return tuple(mutable_banks)

def solve(data: list[int]) -> tuple[int, int]:
    memory_banks = tuple(data)
    bank_cycle = {}
    cycle = 0
    while memory_banks not in bank_cycle:
        bank_cycle[memory_banks] = cycle
        memory_banks = redistribute(memory_banks)
        cycle += 1   
    return cycle, cycle - bank_cycle[memory_banks]
