from aocd.models import Puzzle

def parse(input):
    return set((col, row) for row, line in enumerate(input.splitlines()) for col, char in enumerate(line) if char == "#")

def solve(locations):
    ordered = sorted(locations)
    a,b = 0,0
    for i,(x1,y1) in enumerate(ordered):
        for (x2,y2) in ordered[i+1:]:
            if y2 <= y1: continue
            dx = x2 - x1
            dy = y2 - y1
            if all(coord in locations for coord in ((x1+dy, y1-dx), (x2+dy, y2-dx))):
                b += 1
                if x1 == x2: a += 1
    return a,b

puzzle = Puzzle(2026, 3)
data = parse(puzzle.input_data)
a,b = solve(data)
print("part A", a)
print("part B", b)
