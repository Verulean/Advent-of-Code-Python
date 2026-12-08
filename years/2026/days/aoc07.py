from util import solve_equations


def solve(data: list[str]) -> tuple[str, str]:
    eqns=[]
    for line in data:
        match line.split():
            case [loc, "is", "at", pos]:
                x, y = pos.split(",")
                eqns.append(f"x{loc} == {x}")
                eqns.append(f"y{loc} == {y}")
            case [midpoint, "is", "between", a, "and", b]:
                eqns.append(f"x{midpoint} == (x{a} + x{b}) / 2")
                eqns.append(f"y{midpoint} == (y{a} + y{b}) / 2")
            case [a, "is", offset, "from", b]:
                dx, dy = offset.split(",")
                eqns.append(f"x{a} == x{b} + {dx}")
                eqns.append(f"y{a} == y{b} + {dy}")

    sol = solve_equations(*eqns)
    def get_position(name: str) -> str:
        x, y = f"x{name}", f"y{name}"
        return f"{sol[x]},{sol[y]}"

    return get_position("SHOVEL"), get_position("X")
