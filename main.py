def bubble_sort(numbers):
    """
    Sort a sequence of numbers using the bubble sort algorithm.
    This implementation has been refactored.
    Args:
        numbers: The sequence of numbers to sort.
    Returns:
        A new list containing the numbers sorted in ascending order.
    """
    numbers = numbers.copy()

    for i in range(len(numbers)):
        swapped = False

        for j in range(len(numbers) - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True

        if not swapped:
            break

    return numbers

def sum_of_squares(numbers):
    """
    Return the sum of the squares of all numbers in the iterable.

    Simplified: The input is squared and summed.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        The sum of the squared values.
    """
    return sum(number ** 2 for number in numbers)