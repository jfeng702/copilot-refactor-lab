import pytest

from main import bubble_sort, sum_of_squares



@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([64, 34, 25, 12, 22, 11, 90], [11, 12, 22, 25, 34, 64, 90]),
        ([1, 2, 3], [1, 2, 3]),
        ([], []),
        ([3, 1, 3, 2, 1], [1, 1, 2, 3, 3]),
        ([2], [2]),
    ],
)
def test_bubble_sort(numbers, expected):
    assert bubble_sort(numbers) == expected


def test_bubble_sort_does_not_mutate_input():
    numbers = [3, 1, 2]

    result = bubble_sort(numbers)

    assert result == [1, 2, 3]
    assert numbers == [3, 1, 2]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([0, 0, 0], 0),
        ([-2, 3], 13),
        ([], 0),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_a_generator():
    numbers = (number for number in range(1, 4))

    assert sum_of_squares(numbers) == 14
