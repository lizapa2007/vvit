from calculations import calc, countpos, mx

result = calc([10, 20, 30])
print("Среднее значение:", result)

maximum = mx([-10, -5, -20])
print("Максимальное значение:", maximum)

positive = countpos([-1, 0, 1])
print("Количество положительных:", positive)