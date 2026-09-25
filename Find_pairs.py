def find_pairs(numbers, target):
    target_number = [numbers[0], numbers[1]]
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            tar = numbers[i] + numbers[j]
            if tar == target:
                target_number = [numbers[i], numbers[j]]
    return target_number

test1 = find_pairs([13, 4, 5, 6, 10, 11, 18], 21)
test2 = find_pairs([18, 9, 8, 15, 7, 2], 33)
print(test1)
print(test2)
