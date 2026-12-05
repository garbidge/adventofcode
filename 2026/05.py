from collections import deque
from aocd.models import Puzzle

def map_func(button):
    match button:
        case 'oct': return lambda x: int(oct(x)[2:])
        case 'bksp': return lambda x: x // 10
        case mult if mult.startswith('*'): return lambda x: x * int(mult[1:])
        case div if div.startswith('/'): return lambda x: x // int(div[1:])
        case repl if '->' in repl: return lambda x: int(str(x).replace(str(repl.split('->')[0]), str(repl.split('->')[1])))
        case _: return lambda x: int(str(x) + button)

def solve(button_funcs, condition):
    seen = {0}
    q = deque(((0,0),))
    while q:
        value,press_count = q.popleft()
        for func in button_funcs:
            if (next_val := func(value)) not in seen and condition(next_val, press_count + 1):
                seen.add(next_val)
                q.append((next_val, press_count + 1))
    return sum(seen)

puzzle = Puzzle(2026, 5)
button_funcs = [map_func(button[1:-1]) for button in puzzle.input_data.split()]
print("part A", solve(button_funcs, lambda value,press_count: press_count <= 3))
print("part B", solve(button_funcs, lambda value,press_count: value <= 9999))
