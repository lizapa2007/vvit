from calculations import analyze_numbers, calculate_average, count_positive, find_max


def main():
    print("Среднее значение:", calculate_average([10, 20, 30]))
    print("Максимальное значение:", find_max([-10, -5, -20]))
    print("Количество положительных:", count_positive([-1, 0, 1]))
    print("Анализ [3, 7, 5]:", analyze_numbers([3, 7, 5]))
    print("Анализ [-4, -2, -9]:", analyze_numbers([-4, -2, -9]))


if __name__ == "__main__":
    main()
