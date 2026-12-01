from aocd.examples import Example
from aocd.models import Puzzle
from termcolor import colored
from utils import (  # noqa
    flatten,
    ints,
    lmap,
    lmapsub,
    pgriddict,
    pgridint,
    pgrp,
    pgrpint,
    pgrpints,
    pint,
    plint,
    preg,
    pstrip,
)

def parse(input):
    *shapes, regions = input.split('\n\n')
    shapes = [x.count('#') for x in shapes]
    regions = [parse_region(r) for r in regions.splitlines()]
    return shapes, regions

def parse_region(r):
    size, quantities = r.split(': ')
    w, h = map(int, size.split('x'))
    quantities = [int(n) for n in quantities.split()]
    return w, h, quantities

def part_a(shapes, regions):
    present_block_size = 9
    valid = []
    unknown = []
    invalid = []
    for w, h, quantities in regions:
        total_size = w * h
        num_presents = sum(quantities)
        minimum_size = sum([q * shapes[i] for i,q in enumerate(quantities)])
        if total_size >= num_presents * present_block_size:
            valid.append((w, h, quantities))
        elif total_size < minimum_size:
            invalid.append((w, h, quantities))
        else:
            unknown.append((w, h, quantities))
    if len(unknown) == 0:
        return len(valid)

def part_b(data):
    return 0

puzzle = Puzzle(2025, 12)
data = parse(puzzle.input_data)
a = part_a(*data)
print("part A", a)
# puzzle.answer_a = a

b = part_b(data)
print("part B", b)
# puzzle.answer_b = b
