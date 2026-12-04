from aocd.models import Puzzle

def is_valid(line, size):
    return all(len({c for c in line[i::size] if c != '?'}) <= 1 for i in range(size))

def find_length(line):
    return next(size for size in range(1, len(line)+1) if is_valid(line, size))

puzzle = Puzzle(2026, 4)
data = puzzle.input_data.splitlines()
print("part A", sum(find_length(line) for line in data))
print("part B", find_length(''.join(data)))
