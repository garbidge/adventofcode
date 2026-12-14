from aocd.models import Puzzle
import z3

def parse(data):
    symbols, solver = {}, z3.Solver()
    def add_symbols(names):
        for name in names:
            if name not in symbols: symbols[name] = z3.Real(name)
        return [symbols[name] for name in names]
    
    for line in data:
        match line.split():
            case [name, "is", "at", xy]:
                sym_x, sym_y = add_symbols([f'{name}_x', f'{name}_y'])
                x,y = map(int, xy.split(','))
                solver.add(sym_x == x, sym_y == y)
            case [end, "is", xy, "from", start]:
                end_x, end_y, start_x, start_y = add_symbols([f'{end}_x', f'{end}_y', f'{start}_x', f'{start}_y'])
                x,y = map(int, xy.split(','))
                solver.add(end_x == start_x + x, end_y == start_y + y)
            case [middle, "is", "between", start, "and", end]:
                mx, my, sx, sy, ex, ey = add_symbols([f'{middle}_x', f'{middle}_y', f'{start}_x', f'{start}_y', f'{end}_x', f'{end}_y'])
                solver.add(mx == (sx + ex) / 2, my == (sy + ey) / 2)
    if solver.check() != z3.sat: raise Exception("No solution found")
    return symbols, solver.model()

def format_value(symbols, model, target):
    return f'{model.eval(symbols[f"{target}_x"])},{model.eval(symbols[f"{target}_y"])}'

puzzle = Puzzle(2026, 7)
symbols, model = parse(puzzle.input_data.splitlines())
print("part A", format_value(symbols, model, 'SHOVEL'))
print("part B", format_value(symbols, model, 'X'))