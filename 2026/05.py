from collections import deque
import re
from aocd.models import Puzzle
from utils import preg

def parse(input):
    buttons = preg(input.strip(), '\[(\S+)\]')[0]
    return [map_func(button) for button in buttons]

def map_func(button):
    if button == 'oct':
        return lambda x: int(oct(x)[2:])
    if button == 'bksp':
        return lambda x: int(str(x)[:-1]) if x > 9 else 0
    if (matched := re.match('(\d+)->(\d+)', button)):
        start, end = map(int, matched.groups())
        return lambda x: int(str(x).replace(str(start), str(end)))
    if re.match('\*\d+', button):
        return lambda x: x * int(button[1:])
    if re.match('/\d+', button):
        return lambda x: x // int(button[1:])
    if re.match('\d+', button):
        return lambda x: int(str(x) + button)

def part_a(button_funcs):
    seen = set()
    q = deque(((0,0),))
    while q:
        value,pressed = q.popleft()
        if value in seen: continue
        seen.add(value)
        if pressed < 3:
            for func in button_funcs:
                if (next_val := func(value)) not in seen:
                    q.append((next_val, pressed + 1))
    return sum(seen)

def part_b(button_funcs):
    seen = set()
    q = deque(((0,0),))
    while q:
        value,pressed = q.popleft()
        if value in seen: continue
        if value <= 9999:
            seen.add(value)
            for func in button_funcs:
                if (next_val := func(value)) not in seen:
                    q.append((next_val, pressed + 1))
    return sum(seen)

puzzle = Puzzle(2026, 5)
data = parse(puzzle.input_data)
print("part A", part_a(data))
print("part B", part_b(data))
