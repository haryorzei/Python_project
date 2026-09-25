def find_second_smallest(numbers):
    smallest = numbers[0]
    second_smallest = smallest
    for num in numbers:
        if num < smallest:
            smallest = num
        elif num > smallest and num < second_smallest:
            second_smallest = num
    return second_smallest

print(find_second_smallest([8, 7, 12, 3, 2, 5, 9]))
