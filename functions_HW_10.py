from bisect import bisect_left
from math import sqrt
from typing import Callable, Sequence


def __move_max_to_end[T, K](objects: list[T], size: int,
                            key: Callable[[T], T | K]) -> int:
    n_swaps = 0
    for i in range(size):
        if key(objects[i]) > key(objects[i + 1]):  
            n_swaps += 1
            objects[i], objects[i + 1] = objects[i + 1], objects[i]
    return n_swaps


def bubble_sorted[T, K](items: Sequence[T],
                        key: Callable[[T], T | K] | None = None) -> list[T]:
    result = list(items)
    if key is None:
        key = lambda obj: obj

    unsorted = True
    size = len(items)
    while unsorted:
        size -= 1
        unsorted = bool(__move_max_to_end(result, size, key))
    return result


def merge[T, K](part1: Sequence[T], part2: Sequence[T],
                key: Callable[[T], T | K] | None = None) -> list[T]:
    result: list[T] = []
    i1 = i2 = 0
    len1, len2 = len(part1), len(part2)
    if key is None:
        key = lambda obj: obj

    while i1 < len1 and i2 < len2:
        if key(part1[i1]) > key(part2[i2]): 
            result.append(part2[i2])
            i2 += 1
        else:
            result.append(part1[i1])
            i1 += 1

    result.extend(part1[i1:])
    result.extend(part2[i2:])
    return result


def get_all_range(numbers: Sequence[int], allowed: range | None = None) -> list[int]:
    """
    numbers - sorted list of numbers in ascending order
    allowed - range of numbers (may be empty)
    returns list of numbers that greater or equal minimal value of range and less than maximal value
    for empty range the function returns the empty list
    for missed second argument the function returns the same "numbers"
    """
    if allowed is None:
        return list(numbers)
    if not allowed:
        return []

    left = bisect_left(numbers, allowed.start)
    right = bisect_left(numbers, allowed.stop)
    return list(numbers[left:right])


def get_all_not_in_range(numbers: Sequence[int], disallowed: range) -> list[int]:
    """
    numbers - sorted list of numbers in ascending order
    disallowed - range of numbers (may be empty)
    returns list of numbers from "numbers" that are not in a given range
    """
    if not disallowed:
        return list(numbers)

    left = bisect_left(numbers, disallowed.start)
    right = bisect_left(numbers, disallowed.stop)
    return list(numbers[:left]) + list(numbers[right:])


def my_sorted[T, K](items: Sequence[T], /, *, key: Callable[[T], T | K] | None = None) -> list[T]:
    """
    returns sorted by key list
    implementation according the following algorithm:
    "items" is divided on the parts, each of which contains sqrt(len(items)) items
    Each part should be sorted separately by bubble sorting algorithm that you have already implemented
    After that all parts should be merged.
    No limitations for extra space
    Note: To use "sqrt" function from the module "math". This function returns float type
          so you should apply function "int" and the last part may contain more items
    """
    n = len(items)
    if n < 2:
        return list(items)

    part_size = int(sqrt(n))
    result: list[T] = []
    for start in range(0, n, part_size):
        sorted_part = bubble_sorted(items[start:start + part_size], key)
        result = merge(result, sorted_part, key)
    return result
