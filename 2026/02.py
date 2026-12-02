from typing import Counter
from aocd.models import Puzzle

lookup = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

def part_a(data):
    index = 0
    distance = 0
    for char in data:
        next_index = lookup[char]
        distance += (next_index - index) + (len(lookup) if next_index <= index else 0)
        index = next_index
    return distance

def part_b(data):
    counts = Counter(data)
    index = 0
    distance = 0
    for (char, next_index) in lookup.items():
        if char in counts:
            offset = index - next_index
            distance += (counts[char] * len(lookup)) + offset
            index = next_index
    return distance

puzzle = Puzzle(2026, 2)
data = list(puzzle.input_data.strip())
print("part A", part_a(data))
print("part B", part_b(data))
