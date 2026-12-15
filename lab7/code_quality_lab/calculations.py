def calculate_average(numbers):
    if not numbers:
        raise ValueError("Список не должен быть пустым")
    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)


def find_max(numbers):
    max_value = numbers[0]
    for number in numbers:
        if number > max_value:
            max_value = number
    return max_value


def count_positive(numbers):
    count = 0
    for number in numbers:
        if number > 0:
            count += 1
    return count