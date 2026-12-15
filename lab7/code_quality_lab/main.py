from calculations import calculate_average, count_positive, find_max

average = calculate_average([10, 20, 30])
print("Среднее значение:", average)

maximum = find_max([-10, -5, -20])
print("Максимальное значение:", maximum)

positive = count_positive([-1, 0, 1])
print("Количество положительных:", positive)

assert calculate_average([10, 20, 30]) == 20, "Неверное среднее значение"
assert find_max([-10, -5, -20]) == -5, "Неверное максимальное значение"
assert count_positive([-1, 0, 1]) == 1, "Неверное количество положительных"

print("Все проверки пройдены")
