def process_input(file_path):
    with open(file_path, 'r') as f:
        return f.read().split('\n')

def part_1(joltage_ratings):
    sum = 0

    for rating in joltage_ratings:
        maximum = max(list(rating))
        maxLastIndex = rating.index(maximum)

        another = (maxLastIndex == len(rating) - 1) and rating[:maxLastIndex] or rating[maxLastIndex + 1:]
        sec_maximum = max(list(another))

        sum += (maxLastIndex == len(rating) - 1) and int(sec_maximum + maximum) or int(maximum + sec_maximum)
    
    return sum

def part_2(joltage_ratings):
    total = 0
    
    for bank in joltage_ratings:
        jolt = []

        for i in range(11):
            max_digit = max(bank[:i - 11])
            idx = bank.index(max_digit)
            jolt.append(max_digit)
            bank = bank[idx + 1:]

        jolt.append(max(bank))
        total += int(''.join(jolt))

    return total

if __name__ == "__main__":
    file_path = './3-Lobby/input.txt'
    joltage_ratings = process_input(file_path)
    
    print(part_1(joltage_ratings))
    print(part_2(joltage_ratings))