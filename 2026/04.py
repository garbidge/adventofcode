from aocd.models import Puzzle

def is_valid(line, pattern):
    for i in range(len(line)):
        if line[i] != '?':
            mod = i % len(pattern)
            if pattern[mod] == '?': pattern[mod] = line[i]
            elif pattern[mod] != line[i]: return False
    return True

def find_length(line):
    return next(i for i in range(1, len(line)+1) if is_valid(line, list(line[:i])))

puzzle = Puzzle(2026, 4)
data = puzzle.input_data.splitlines()
print("part A", sum(find_length(line) for line in data))
print("part B", find_length(''.join(data)))
