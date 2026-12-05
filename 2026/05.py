from collections import deque
from aocd.models import Puzzle

def map_func(button):
    match button:
        case 'oct': return lambda x: int(oct(x)[2:])
        case 'bksp': return lambda x: int(str(x)[:-1]) if x > 9 else 0
        case mult if mult.startswith('*'): return lambda x: x * int(mult[1:])
        case div if div.startswith('/'): return lambda x: x // int(div[1:])
        case repl if '->' in repl:
            start, end = map(int, repl.split('->'))
            return lambda x: int(str(x).replace(str(start), str(end)))
        case _: return lambda x: int(str(x) + button)

def solve(button_funcs, condition):
    seen = set()
    q = deque(((0,0),))
    while q:
        value,pressed = q.popleft()
        if value in seen: continue
        if condition(value, pressed):
            seen.add(value)
            for func in button_funcs:
                if (next_val := func(value)) not in seen:
                    q.append((next_val, pressed + 1))
    return sum(seen)

puzzle = Puzzle(2026, 5)
button_funcs = [map_func(button[1:-1]) for button in puzzle.input_data.split()]
print("part A", solve(button_funcs, lambda value,pressed: pressed <= 3))
print("part B", solve(button_funcs, lambda value,pressed: value <= 9999))
