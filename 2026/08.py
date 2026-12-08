from aocd.models import Puzzle

def parse(input):
    seed, start, length = [line.split(': ')[1] for line in input.splitlines()]
    return [seed, int(start) - 1, int(length)]

def calculate(seed, start, length):
    cache = {i: c for i, c in enumerate(seed)}
    
    def char_at(index):
        if index not in cache:
            size = len(seed)
            n = 0
            while size < index + 1:
                n += 1
                size += n
            position_inside = index - (size - n)
            reverse = n - position_inside - 1
            cache[index] = char_at(n - 1 + reverse)
        return cache[index]

    return ''.join(char_at(i) for i in range(start, start + length))

puzzle = Puzzle(2026, 8)
seed, start, length = parse(puzzle.input_data)
print("part A", calculate(seed, start, length))
print("part B", calculate(seed, start + 100000000000000, length))