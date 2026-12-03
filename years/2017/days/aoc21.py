from collections import Counter
import numpy as np


Rule = tuple[list[np.ndarray], np.ndarray]

def to_array(pattern: list[str]) -> np.ndarray:
    return np.array([[c == "#" for c in row] for row in pattern])

def get_pattern_orientations(pattern: np.ndarray) -> list[np.ndarray]:
    orientations = []
    for _ in range(4):
        orientations.append(pattern)
        pattern = np.rot90(pattern)
    pattern = np.flip(pattern, axis=1)
    for _ in range(4):
        orientations.append(pattern)
        pattern = np.rot90(pattern)
    return orientations

def get_end_tiles(pattern: np.ndarray) -> list[np.ndarray]:
    if pattern.shape == (3, 3):
        return [pattern]
    return [pattern[:2,:2], pattern[:2,2:], pattern[2:,:2], pattern[2:, 2:]]

def find_rule(rules: list[Rule], pattern: np.ndarray) -> int | None:
    for i, (patterns, _) in enumerate(rules):
        if pattern.shape != patterns[0].shape:
            continue
        if any(np.array_equal(pattern, comparison) for comparison in patterns):
            return i

def run_program(rules: list, start: np.ndarray, iterations: int) -> np.ndarray:
    grid = start
    size = grid.shape[0]
    for _ in range(iterations):
        old_chunk, new_chunk = (2, 3) if size % 2 == 0 else (3, 4)
        new_size = size // old_chunk * new_chunk
        new_grid = np.full((new_size, new_size), False)
        for i in range(size // old_chunk):
            for j in range(size // old_chunk):
                chunk = grid[old_chunk * i : old_chunk * (i + 1), old_chunk * j : old_chunk * (j + 1)]
                rule_index = find_rule(rules, chunk)
                if rule_index is not None:
                    new_grid[new_chunk * i : new_chunk * (i + 1), new_chunk * j : new_chunk * (j + 1)] = rules[rule_index][1]
        grid = new_grid
        size = new_size
    return grid

def solve(data: list[str]) -> tuple[np.intp, int]:
    rules: list[Rule] = []

    # Parse enhancement rules into 2x2/3x3 patterns
    for line in data:
        start, end = (piece.split("/") for piece in line.split(" => "))
        rules.append((
            get_pattern_orientations(to_array(start)),
            to_array(end)
        ))
    
    # Part 1
    start_pattern = to_array([".#.", "..#", "###"])
    ans1 = np.count_nonzero(run_program(rules, start_pattern, 5))

    # Part 2
    # Pre-compute pattern transforms after 3 iterations
    start_id = find_rule(rules, start_pattern)
    pixel_count = {}
    pattern_map = {}
    for i, (source_patterns, _) in enumerate(rules):
        source_pattern = source_patterns[0]
        if source_pattern.shape != (3, 3):
            continue
        pixel_count[i] = np.count_nonzero(source_pattern)
        end_pattern_counts = Counter()
        end = run_program(rules, source_pattern, 3)
        for ii in range(3):
            for jj in range(3):
                end_pattern = end[3 * ii : 3 * (ii + 1), 3 * jj : 3 * (jj + 1)]
                rule_id = find_rule(rules, end_pattern)
                if rule_id is not None:
                    end_pattern_counts[rule_id] += 1
        pattern_map[i] = end_pattern_counts

    # Transform start 6 times (3 * 6 = 18 iterations)
    patterns = { start_id: 1 }
    for _ in range(6):
        new_patterns = Counter()
        for source_id, source_count in patterns.items():
            for transformed_id, transformed_count in pattern_map[source_id].items():
                new_patterns[transformed_id] += source_count * transformed_count
        patterns = new_patterns
    
    ans2 = sum(pixel_count[pattern_id] * count for pattern_id, count in patterns.items())

    return ans1, ans2
