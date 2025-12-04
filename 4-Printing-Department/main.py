def process_input(file_path):
    with open(file_path, 'r') as f:
        lines = f.read().split('\n')
        roll_stack = []
        for line in lines:
            roll_stack.append([c for c in line])

    return roll_stack

def part_1(roll_stack):
    total = 0

    for i in range(len(roll_stack)):
        for j in range(len(roll_stack[i])):
            adjacent_count = 0
            for r in [-1, 0, 1]:
                for c in [-1, 0, 1]:
                    rr, cc = i + r, j + c
                    if 0 <= rr < len(roll_stack) and 0 <= cc < len(roll_stack[i]):
                        if (r != 0 or c != 0) and roll_stack[rr][cc] == roll_stack[i][j] and roll_stack[i][j] == '@':
                            adjacent_count += 1
            if roll_stack[i][j] == '@' and adjacent_count < 4:
                total += 1
        
    return total

def part_2(roll_stack):
    total = 0
    prev_total = -1

    while prev_total != total:
        prev_total = total
        for i in range(len(roll_stack)):
            for j in range(len(roll_stack[i])):
                adjacent_count = 0
                for r in [-1, 0, 1]:
                    for c in [-1, 0, 1]:
                        rr, cc = i + r, j + c
                        if 0 <= rr < len(roll_stack) and 0 <= cc < len(roll_stack[i]):
                            if (r != 0 or c != 0) and roll_stack[rr][cc] == roll_stack[i][j] and roll_stack[i][j] == '@':
                                adjacent_count += 1
                if roll_stack[i][j] == '@' and adjacent_count < 4:
                    total += 1
                    roll_stack[i][j] = '.'
            
    return total

if __name__ == "__main__":
    file_path = './4-Printing-Department/input.txt'
    roll_stack = process_input(file_path)
    
    print(part_1(roll_stack))
    print(part_2(roll_stack))