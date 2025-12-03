def process_input(file_path):
    with open(file_path, 'r') as f:
        return f.read().split('\n')

MAX = 100
def part_1(combinations):
    turnings = 50
    zero_count = 0
    for turn in combinations:
        dir = turn[0]
        steps = int(turn[1:])
        match dir:
            case 'L':
                turnings = (turnings - steps) % MAX
            case 'R':
                turnings = (turnings + steps) % MAX

        if turnings == 0:
            zero_count += 1
    return zero_count

def part_2(combinations):
    position = 50
    zero_count = 0
    
    for turn in combinations:
        direction = turn[0]
        steps = int(turn[1:])
        
        if direction == 'L':
            # Moving left (counter-clockwise)
            for _ in range(steps):
                position = (position - 1) % MAX
                if position == 0:
                    zero_count += 1
        else:  # direction == 'R'
            # Moving right (clockwise)
            for _ in range(steps):
                position = (position + 1) % MAX
                if position == 0:
                    zero_count += 1
    
    return zero_count

if __name__ == "__main__":
    file_path = './1-Secret-Entrance/input.txt'
    combinations = process_input(file_path)

    print("Part 1:", part_1(combinations))
    print("Part 2:", part_2(combinations))