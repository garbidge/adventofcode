from collections import deque
import itertools
import math
from aocd.examples import Example
from aocd.models import Puzzle
from numpy import integer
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
import sympy

def parse(input):
    return [parse_line(line) for line in input.splitlines()]

def parse_line(line):
    without_braces = line.replace("{", "").replace("}", "").replace('(', "").replace(')', "").replace('[', "").replace(']', "").split(' ')
    lights = [c == '#' for c in without_braces[0]]
    wiring = [[int(n) for n in group.split(',')] for group in without_braces[1:-1]]
    jolts = tuple(int(n) for n in without_braces[-1].split(','))
    return (lights, wiring, jolts)

def part_a(data):
    return sum(min_buttons(*x) for x in data)

def min_buttons(lights, wiring, jolts):
    q = deque()
    q.append(([False] * len(lights), 0, None))
    while q:
        state, pressed, last_button = q.popleft()
        if all(lights[i] == state[i] for i in range(len(lights))):
            return pressed

        for i,buttons in enumerate(wiring):
            if i == last_button:
                continue
            new_state = state[:]
            for b in buttons:
                new_state[b] = not new_state[b]
            q.append((new_state, pressed + 1, i))

def part_b(data):
    total = 0
    for i,x in enumerate(data):
        v = j2(*x)
        total += v
        print(f"Line {i}/{len(data)}: {v}")
    return total

def j2(lights, wiring, jolts):
    buttons = sympy.symbols([f'b{i}' for i in range(len(wiring))], integer=True)
    equations = [] #[sympy.Ge(b, 0) for b in buttons]
    for jolt_index,jolt_value in enumerate(jolts):
        matching_buttons = [buttons[i] for i,wires in enumerate(wiring) if jolt_index in wires]
        equations.append(sympy.Eq(sum(matching_buttons), jolt_value))
        # for x in matching_buttons:
        #     equations.append(sympy.Ge(x, 0))
        #     equations.append(sympy.Le(x, jolt_value))
    equations.append(sympy.Eq(buttons[5], 0))
    equations.append(sympy.Eq(buttons[3], 0))
    solution = sympy.solve(equations, buttons, dict=True)[0]
    print(solution)
    exit()
    return 0

puzzle = Puzzle(2025, 10)
for i, x in enumerate(puzzle.examples):
    example: Example = x
    print("========================================")
    print(f"Example {i+1}\n")
    print(example.input_data, "\n")
    parsed = parse(example.input_data)
    for x in parsed:
        print(x)
    a = part_a(parsed)
    print(
        "a",
        example.answer_a,
        a,
        colored("CORRECT", "green")
        if example.answer_a == str(a)
        else colored("INCORRECT", "red"),
    )
    b = part_b(parsed)
    print(
        "b",
        example.answer_b,
        b,
        colored("CORRECT", "green")
        if example.answer_b == str(b)
        else colored("INCORRECT", "red"),
    )

print("========================================")

#exit()

data = parse(puzzle.input_data)
# a = part_a(data)
# print("part A", a)

b = part_b(data)
print("part B", b)
#puzzle.answer_b = b
