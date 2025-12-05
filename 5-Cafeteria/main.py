def process_input(file_path):
    with open(file_path, 'r') as f:
        ingredients = f.read().split('\n\n')
        fresh_ingredients = ingredients[0].split('\n')
        available_ingredients = ingredients[1].split('\n')

    return fresh_ingredients, available_ingredients

def part_1(fresh_ingredients, available_ingredients):
    fresh_ingredients = [item.split('-') for item in fresh_ingredients]
    available_ingredients = list(map(int, available_ingredients))

    total = 0
    for ingredient in available_ingredients:
        if fresh_ingredients_present(ingredient, fresh_ingredients):
            total += 1
    
    return total

def fresh_ingredients_present(ingredient, fresh_ingredients):
    for range_item in fresh_ingredients:
        low, high = map(int, range_item)
        if low <= ingredient <= high:
            return True
    return False

def part_2(fresh_ingredients): 
    fresh_ingredients = [item.split('-') for item in fresh_ingredients]
    fresh_ingredients = sorted([list(map(int, inner)) for inner in fresh_ingredients])

    fresh_range_without_overlap = []
    for ingredient in fresh_ingredients:
        if not fresh_range_without_overlap or fresh_range_without_overlap[-1][1] < ingredient[0]:
            fresh_range_without_overlap.append(ingredient)
        else:
            fresh_range_without_overlap[-1][1] = max(fresh_range_without_overlap[-1][1], ingredient[1])

    possible_fresh = 0
    for r in fresh_range_without_overlap:
        low, high = r
        possible_fresh += (high - low + 1)
    
    return possible_fresh

if __name__ == "__main__":
    file_path = './5-Cafeteria/input.txt'
    fresh_ingredients, available_ingredients = process_input(file_path)
    
    print(part_1(fresh_ingredients, available_ingredients))
    print(part_2(fresh_ingredients))
