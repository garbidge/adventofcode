import math
from collections import Counter
from aocd.models import Puzzle
from utils import pint

puzzle = Puzzle(2026, 1)
amounts = Counter(pint(puzzle.input_data))
ordered = sorted(amounts, key=lambda k: amounts[k])
print("part A", math.prod(ordered[-3:]))
print("part B", math.prod(ordered[:3]))