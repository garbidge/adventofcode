from aocd.models import Puzzle
import z3

def parse(data):
    symbols, equations = {}, []
    def add_symbols(names):
        for name in names:
            if name not in symbols: symbols[name] = z3.Real(name)
        return [symbols[name] for name in names]
    
    for line in data:
        match line.split():
            case [name, "is", "at", xy]:
                sym_x, sym_y = add_symbols([f'{name}_x', f'{name}_y'])
                x,y = map(int, xy.split(','))
                equations.append(sym_x == x)
                equations.append(sym_y == y)
            case [end, "is", xy, "from", start]:
                end_x, end_y, start_x, start_y = add_symbols([f'{end}_x', f'{end}_y', f'{start}_x', f'{start}_y'])
                x,y = map(int, xy.split(','))
                equations.append(end_x == start_x + x)
                equations.append(end_y == start_y + y)
            case [middle, "is", "between", start, "and", end]:
                mx, my, sx, sy, ex, ey = add_symbols([f'{middle}_x', f'{middle}_y', f'{start}_x', f'{start}_y', f'{end}_x', f'{end}_y'])
                equations.append(mx == (sx + ex) / 2)
                equations.append(my == (sy + ey) / 2)
    return symbols, equations

def solve(symbols, equations, target):
    solver = z3.Solver()
    solver.add(*equations)
    if solver.check() != z3.sat: raise Exception("No solution found")
    model = solver.model()
    return f'{model.eval(symbols[f"{target}_x"])},{model.eval(symbols[f"{target}_y"])}'

puzzle = Puzzle(2026, 7)
symbols, equations = parse(puzzle.input_data.splitlines())
print("part A", solve(symbols, equations, 'SHOVEL'))
print("part B", solve(symbols, equations, 'X'))