from aocd.models import Puzzle

def part_a(data):
    acc = 2026
    for line in data.splitlines():
        expression, _, condition = line[6:].partition(' if ')
        if condition:
            _,operator,value = condition.split()
            value = int(value)
            if (operator == '>' and acc <= value) or (operator == '<' and acc >= value):
                continue
        a,operator,b = expression.split()
        if operator == '+': acc = acc + int(b)
        elif operator == '-': acc = int(a) - acc
    return acc

def part_b(data):
    ranges = {(2026, 2026)}
    for line in reversed(data.splitlines()):
        next_values = set()
        expression, _, condition = line[6:].partition(' if ')
        a,operator,b = expression.split()
        if operator == '+':
            b = int(b)
            calculate_val = lambda rng: (rng[0] - b, rng[1] - b)
        elif operator == '-':
            a = int(a)
            calculate_val = lambda rng: (a - rng[1], a - rng[0])
        if not condition:
            next_values = {calculate_val(rng) for rng in ranges}
        else:
            _,operator,value = condition.split()
            value = int(value)
            if operator == '<':
                for (lower,upper) in ranges:
                    next_lower, next_upper = calculate_val((lower, upper))
                    if value <= upper: next_values.add((max(lower, value), upper))
                    if not value <= next_lower: next_values.add((next_lower, min(next_upper, value-1)))
            else:
                for (lower,upper) in ranges:
                    next_lower, next_upper = calculate_val((lower, upper))
                    if value >= lower: next_values.add((lower, min(upper, value)))
                    if not value >= next_upper: next_values.add((max(next_lower, value+1), next_upper))
        ranges = combine_ranges(next_values)
    return sum(upper - lower + 1 for lower, upper in ranges)

def combine_ranges(ranges):
    ranges = sorted(ranges)
    merged = [ranges[0]]
    for low, high in ranges[1:]:
        prev_low, prev_high = merged[-1]
        if low <= prev_high + 1: merged[-1] = (prev_low, max(prev_high, high))
        else: merged.append((low, high))
    return merged

puzzle = Puzzle(2026, 11)
print("part A", part_a(puzzle.input_data))
print("part B", part_b(puzzle.input_data))
