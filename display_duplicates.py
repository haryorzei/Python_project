def display_duplicates(numbers):
    num = []
    count = 0
    for i in range(len(numbers)):
        for j in range(i+1, len(numbers)):
            if numbers[i] == numbers[j]:
                if numbers[i] not in num:
                    num.append(numbers[i])
                    count += 1
    return num

print(display_duplicates([2, 5, 2, 7, 8, 8, 7, 5, 2]))
