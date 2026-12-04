from collections import Counter
from aocd.models import Puzzle

lookup = {char: index for index,char in enumerate('roygbv')}
size = len(lookup)

def part_a(data):
    index, distance = 0, 0
    for char in data:
        next_index = lookup[char]
        distance += ((next_index - index) % size) or size
        index = next_index
    return distance

def part_b(data):
    index, distance, counts = 0, 0, Counter(data)
    for (char, next_index) in lookup.items():
        if char in counts:
            distance += (counts[char] * size) + (index - next_index)
            index = next_index
    return distance

puzzle = Puzzle(2026, 2)
data = list(puzzle.input_data.strip())
print("part A", part_a(data))
print("part B", part_b(data))
