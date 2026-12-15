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


def analize(a):
    if len(a) == 0:
        return None
    s = 0
    mx = 0
    mn = 0
    for x in a:
        s += x
        mx = max(mx, x)
        mn = min(mn, x)
    return mn, mx, s / len(a)
