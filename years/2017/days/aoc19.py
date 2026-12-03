from collections import defaultdict
from util import D4, NORTH, EAST, SOUTH, WEST


fmt_dict = { "strip": False }

Point2D = tuple[int, int]

def is_connected(current: str, neighbor: str, is_vertical: bool) -> bool:
    if current.isalpha():
        return neighbor == "+" or neighbor == ("|" if is_vertical else "-")
    return neighbor.isalpha() or neighbor == ("|" if is_vertical else "-")

class TubeDiagram:
    opposites = { NORTH: SOUTH, SOUTH: NORTH, EAST: WEST, WEST: EAST }

    def __init__(self, diagram: list[str]):
        M, N = len(diagram), len(diagram[0])
        self.__start = (-1, -1)
        self.__letters = {}
        self.__junctions_i = defaultdict(list)
        self.__junctions_j = defaultdict(list)
        for i, row in enumerate(diagram):
            for j, c in enumerate(row):
                if i == 0 and c == "|":
                    self.__start = (i, j)
                is_alpha = c.isalpha()
                if is_alpha or c == "+":
                    if is_alpha:
                        self.__letters[(i, j)] = c
                    output_directions = set()
                    for di, dj in D4:
                        ii, jj = i + di, j + dj
                        if 0 <= ii < M and 0 <= jj < N:
                            adj = diagram[ii][jj]
                            if is_connected(c, adj, di != 0):
                                output_directions.add((di, dj))
                    # check for a tube crossing on the other side
                    if len(output_directions) == 1:
                        (di, dj), *_ = output_directions
                        ii, jj = i - 2 * di, j - 2 * dj
                        if 0 <= ii < M and 0 <= jj < N:
                            adj = diagram[ii][jj]
                            if is_connected(c, adj, di != 0):
                                output_directions.add((-di, -dj))
                    if len(output_directions) == 2:
                        d1, d2 = output_directions
                        self.__add_junction(i, j, { TubeDiagram.opposites[d1]: d2, TubeDiagram.opposites[d2]: d1 })
                    else: # end of the tube
                        d, *_ = output_directions
                        self.__add_junction(i, j, { TubeDiagram.opposites[d]: None })

    def __add_junction(self, i: int, j: int, direction_map: dict[Point2D, Point2D | None]):
        self.__junctions_i[i].append((j, direction_map))
        self.__junctions_j[j].append((i, direction_map))

    def __get_next_junction(self, position: Point2D, direction: Point2D) -> tuple[Point2D, Point2D | None]:
        i, j = position
        match direction:
            case (-1, 0):
                for ii, dir_map in reversed(self.__junctions_j[j]):
                    if ii < i:
                        return (ii, j), dir_map[direction]
            case (1, 0):
                for ii, dir_map in self.__junctions_j[j]:
                    if ii > i:
                        return (ii, j), dir_map[direction]
            case (0, 1):
                for jj, dir_map in self.__junctions_i[i]:
                    if jj > j:
                        return (i, jj), dir_map[direction]
            case (0, -1):
                for jj, dir_map in reversed(self.__junctions_i[i]):
                    if jj < j:
                        return (i, jj), dir_map[direction]
        return position, direction

    def navigate_tube(self) -> tuple[str, int]:
        letters = ""
        distance = 1 # counting starting line

        position = self.__start
        direction = SOUTH
        while direction is not None:
            new_position, direction = self.__get_next_junction(position, direction)
            distance += abs(new_position[0] - position[0]) + abs(new_position[1] - position[1])
            letter = self.__letters.get(new_position)
            if letter is not None:
                letters += letter
            position = new_position
        
        return letters, distance

def solve(data: list[str]) -> tuple[str, int]:
    diagram = TubeDiagram(data)
    return diagram.navigate_tube()
