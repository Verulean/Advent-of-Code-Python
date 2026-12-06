from collections import deque
from itertools import product


fmt_dict = {
    "cast_type": lambda x: x[1:-1],
    "sep": " "
}

def maybe_value(current: int, next: int) -> int:
    return next if next < 10_000 else current

def press_buttons(*buttons: list[str], value: int = 0) -> int:
    for button in buttons:
        if button == "oct":
            new_value = int(oct(value)[2:])
        elif button == "bksp":
            new_value = value // 10
        elif button[0] == "*":
            new_value = value * int(button[1:])
        elif button[0] == "/":
            new_value = value // int(button[1:])
        elif button.isnumeric():
            new_value = value * 10 ** (len(button)) + int(button)
        else:
            a, b = button.split("->")
            new_value = int(str(value).replace(a, b))
        if new_value < 10_000:
            value = new_value
    return value

def solve(data: list[str]) -> tuple[int, int]:
    ans1 = sum({ press_buttons(*buttons) for buttons in product(*([data] * 3)) })
    seen = set()
    q = deque([0])
    while q:
        value = q.pop()
        if value in seen:
            continue
        for button in data:
            new_value = press_buttons(button, value=value)
            q.append(new_value)
        seen.add(value)
    
    return ans1, sum(seen)
