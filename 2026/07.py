from collections import defaultdict
import re
from aocd.models import Puzzle
from utils import tuple_add, tuple_sub

def map_functions(data):
    funcs = defaultdict(list)
    for line in data:
        if (match := re.match(r"(\w+) is at (\d+),(\d+)", line)):
            name, x, y = match.groups()
            funcs[name].append(constant_value(int(x), int(y)))
        elif (match := re.match(r"(\w+) is ([\+-]\d+),([\+-]\d+) from (\w+)", line)):
            end, x, y, start = match.groups()
            funcs[start].append(evaluated_value(-int(x), -int(y), end))
            funcs[end].append(evaluated_value(int(x), int(y), start))
        elif (match := re.match(r"(\w+) is between (\w+) and (\w+)", line)):
            middle, start, end = match.groups()
            funcs[middle].append(evaluated_relation(start, end, lambda s, e: tuple(n / 2 for n in tuple_add(s, e))))
            funcs[end].append(evaluated_relation(start, middle, lambda s, m: tuple_add(m, tuple_sub(m, s))))
            funcs[start].append(evaluated_relation(middle, end, lambda m, e: tuple_add(m, tuple_sub(m, e))))
    return funcs

def constant_value(x, y):
    return lambda _: (x, y)

def evaluated_value(dx,dy,target):
    def evaluate(resolve_func):
        value = resolve_func(target)
        return value if value is None else tuple_add(value, (dx, dy))
    return evaluate

def evaluated_relation(a, b, operation):
    def evaluate(resolve_func):
        first, second = resolve_func(a), resolve_func(b)
        return None if first is None or second is None else operation(first, second)
    return evaluate

def resolver(eval_funcs):
    cache = {}
    circular_check = set()
    
    def resolve(name):
        if name not in cache:
            if name in circular_check: return None
            circular_check.add(name)
            try: cache[name] = next((value for f in eval_funcs[name] if (value := f(resolve)) is not None), None)
            finally: circular_check.remove(name)
        return cache[name]
    
    return resolve

def tuple_to_output(t):
    return ','.join(map(str, t))

puzzle = Puzzle(2026, 7)
funcs = map_functions(puzzle.input_data.splitlines())
resolve = resolver(funcs)

print("part A", tuple_to_output(resolve('SHOVEL')))
print("part B", tuple_to_output(resolve('X'))) # doesnt work