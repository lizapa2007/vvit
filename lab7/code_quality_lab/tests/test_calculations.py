import pytest

from calculations import (
    analyze_numbers,
    calculate_average,
    count_positive,
    find_max,
    find_min,
)


def test_average_positive():
    assert calculate_average([10, 20, 30]) == 20


def test_average_single_value():
    assert calculate_average([5]) == 5


def test_average_negative():
    assert calculate_average([-10, 0, 10]) == 0


def test_find_max_negative():
    assert find_max([-10, -5, -20]) == -5


def test_find_max_positive():
    assert find_max([3, 7, 1]) == 7


def test_find_max_single_value():
    assert find_max([4]) == 4


def test_count_positive_with_zero():
    assert count_positive([-1, 0, 1]) == 1


def test_count_positive_all_positive():
    assert count_positive([1, 2, 3]) == 3


def test_count_positive_no_positive():
    assert count_positive([-5, -1, 0]) == 0


def test_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])


def test_find_max_empty_list():
    with pytest.raises(ValueError):
        find_max([])


def test_count_positive_empty_list():
    assert count_positive([]) == 0


def test_find_min_positive():
    assert find_min([3, 7, 5]) == 3


def test_find_min_negative():
    assert find_min([-4, -2, -9]) == -9


def test_analyze_positive():
    assert analyze_numbers([3, 7, 5]) == (3, 7, 5)


def test_analyze_negative():
    assert analyze_numbers([-4, -2, -9]) == (-9, -2, -5)


def test_analyze_mixed():
    assert analyze_numbers([-10, 0, 10]) == (-10, 10, 0)


def test_analyze_single_value():
    assert analyze_numbers([4]) == (4, 4, 4)


def test_analyze_same_values():
    assert analyze_numbers([2, 2, 2]) == (2, 2, 2)


def test_analyze_empty_list():
    with pytest.raises(ValueError):
        analyze_numbers([])
