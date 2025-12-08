from collections import deque
from functools import cache

def process_input(file_path):
    with open(file_path, 'r') as f:
        return [list(line) for line in f.read().split('\n')]

def part_1(manifold):
    start_col = manifold[0].index('S')
    
    beams = deque([(1, start_col)])
    splits = 0
    seen_splits = set()
    visited = {(1, start_col)}

    while beams:
        row, col = beams.popleft()
        next_row = row + 1
        
        if next_row == len(manifold):
            continue
            
        cell = manifold[next_row][col]
        
        if cell == '^':
            if (next_row, col) not in seen_splits:
                splits += 1
                seen_splits.add((next_row, col))
            
            for offset in (-1, 1):
                new_col = col + offset
                if 0 <= new_col < len(manifold[0]) and (next_row, new_col) not in visited:
                    visited.add((next_row, new_col))
                    beams.append((next_row, new_col))
        else:
            if (next_row, col) not in visited:
                visited.add((next_row, col))
                beams.append((next_row, col))
    
    return splits

@cache
def part_2(row, col):
    if row == len(manifold):
        return 1

    cell = manifold[row][col]
    
    if cell == '.' or cell == 'S':
        return part_2(row + 1, col)
    elif cell == '^':
        return part_2(row + 1, col - 1) + part_2(row + 1, col + 1)

if __name__ == "__main__":
    file_path = './7-Laboratories/input.txt'
    manifold = process_input(file_path)

    print(part_1(manifold))
    print(part_2(1, manifold[0].index('S')))