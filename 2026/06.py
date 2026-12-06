from collections import defaultdict, deque
from aocd.models import Puzzle
from utils import tuple_add, tuple_sub

def parse(input):
    lookup = defaultdict(set)
    for line in input.splitlines():
        start,connected = line.split('-')
        start,connected = int(start), map(int, connected.split(','))
        for c in connected:
            lookup[start].add(c)
            lookup[c].add(start)
    return lookup

def corner_dists(data):
    corners = {n: {} for n in data if len(data[n]) == 2}
    for n,distances in corners.items():
        q = deque([(n, 0)])
        while q:
            node, size = q.popleft()
            for neighbor in data[node]:
                if neighbor not in distances:
                    distances[neighbor] = size + 1
                    q.append((neighbor, size + 1))
    return corners

def part_b(data, corners):
    expected = {1: (47,30), 2: (29,59), 3: (56,35)}

    def attempt_top_edge(left, right):
        left_coord, coordinates, row = (0, 0), {left: (0, 0)}, [left]
        current, current_coord = left, left_coord
        while current != right:
            current = next(n for n in sorted(data[current], key=lambda x: -1 if x == right else corners[right][x]))
            current_coord = tuple_add(current_coord, (1, 0))
            coordinates[current] = current_coord
            row.append(current)
        while row:
            next_row = []
            for n in row:
                if (below := next((n for n in data[n] if n not in coordinates), None)):
                    coordinates[below] = tuple_add(coordinates[n], (0, 1))
                    next_row.append(below)
            row = next_row
        differences = set(tuple_sub(expected[c], coordinates[c]) for c in expected)
        if len(differences) == 1:
            return tuple_add(coordinates[2026], differences.pop())
    
    representative = next(c for c in corners.keys())
    ordered = sorted((c for c in corners.keys() if c != representative), key=lambda x: corners[representative][x])
    ordered.insert(1, representative)
    for i in range(len(ordered)):
        left, right = ordered[i], ordered[(i+1) % len(ordered)]
        if (result := attempt_top_edge(left, right)) or (result := attempt_top_edge(right, left)):
            return result


puzzle = Puzzle(2026, 6)
data = parse(puzzle.input_data)
corners = corner_dists(data)
print("part A", next(n for n in data if len({dists[n] for dists in corners.values()}) == 1))
print("part B", ','.join(map(str, part_b(data, corners))))
