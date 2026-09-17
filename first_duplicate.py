def first_duplicate(numbers):
    duplicate = 0
    for i in range(len(numbers)):
        for j in range(i+1, len(numbers)):
            if numbers[i] == numbers[j]:
                duplicate = numbers[i]
    return duplicate
print(first_duplicate([4, 3, 7, 2, 3, 9, 7, 3, 5]))
