import re

def process_input(file_path):
    with open(file_path, 'r') as f:
        return f.read().split(',')

def part_1(ranges):
    sum = 0

    for r in ranges:
        a, b = r.split('-')
        a, b = int(a), int(b)
        
        for num in range(a, b + 1):
            test_num = str(num)
            # Check for repeating multi character digits
            if bool(re.fullmatch(r"(\d+)\1", str(test_num))):
                sum += num

    return sum

def part_2(ranges):
    sum = 0

    for r in ranges:
        a, b = r.split('-')
        a, b = int(a), int(b)
        
        for num in range(a, b + 1):
            test_num = str(num)
            # Check for repeating multi character digits
            if bool(re.fullmatch(r"(\d+)\1+", str(test_num))):
                sum += num

    return sum

if __name__ == "__main__":
    file_path = './2-Gift-Shop/input.txt'
    ranges = process_input(file_path)
    
    print(part_1(ranges))
    print(part_2(ranges))