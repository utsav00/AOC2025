def process_input(file_path):
    with open(file_path, 'r') as f:
        lines = f.read().split('\n')
        return lines[:-1], lines[-1].split()

def convert_to_array(lines):
    array = []
    for number_string in lines:
        array.append(number_string.strip().split())

    return array

def part_1(numbers, operators):
    total = 0

    for i in range(len(numbers[0])):
        op = operators[i]
        temp_result = 0 if op == '+' else 1
        for j in range(len(numbers)):
            if op == '+':
                temp_result += int(numbers[j][i])
            elif op == '*':
                temp_result *= int(numbers[j][i])
        total += temp_result

    return total

def part_2(numbers, operators):
    groups = []
    col_groups = []
    for col in list(zip(*numbers)):
        if set(col) == {' '}:
            if col_groups:
                groups.append(col_groups)
                col_groups = []
        else:
            col_groups.append(col)

    if col_groups:
        groups.append(col_groups)

    total = 0

    for i, col_groups in enumerate(groups):
        op = operators[i]
        temp_result = 0 if op == '+' else 1
        for element in col_groups:
            number = int("".join(element))
            if op == '+':
                temp_result += number
            elif op == '*':
                temp_result *= number
        
        total += temp_result

    return total    

if __name__ == "__main__":
    file_path = './6-Trash-Compactor/input.txt'
    numbers, operators = process_input(file_path)

    print(part_1(convert_to_array(numbers), operators))
    print(part_2(numbers, operators))