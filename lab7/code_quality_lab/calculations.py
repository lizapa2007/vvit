def check_not_empty(numbers):
    if not numbers:
        raise ValueError("Список не должен быть пустым")


def calculate_average(numbers):
    check_not_empty(numbers)
    return sum(numbers) / len(numbers)


def find_max(numbers):
    check_not_empty(numbers)
    max_value = numbers[0]
    for number in numbers[1:]:
        max_value = max(max_value, number)
    return max_value


def count_positive(numbers):
    count = 0
    for number in numbers:
        if number > 0:
            count += 1
    return count


def find_min(numbers):
    check_not_empty(numbers)
    min_value = numbers[0]
    for number in numbers[1:]:
        min_value = min(min_value, number)
    return min_value


def analyze_numbers(numbers):
    return find_min(numbers), find_max(numbers), calculate_average(numbers)
