import pytest

from calculations import calculate_average, count_positive, find_max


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
