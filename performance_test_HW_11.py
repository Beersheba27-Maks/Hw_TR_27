from random import randint
from timeit import timeit
from functions_HW_11 import my_sorted

numbers: list[int] = [randint(1, 100000) for _ in range(100000)]

print(
    f"running time of my_sorted for random list containing {len(numbers)}"
    " numbers:",
    timeit(lambda: my_sorted(numbers), number=1),
)
print(
    f"running time of sorted for random list containing {len(numbers)}"
    " numbers:",
    timeit(lambda: sorted(numbers), number=1),
)

numbers.sort()
print(
    f"running time of my_sorted for sorted list containing {len(numbers)}"
    " numbers:",
    timeit(lambda: my_sorted(numbers), number=1),
)
print(
    f"running time of sorted for sorted list containing {len(numbers)}"
    " numbers:",
    timeit(lambda: sorted(numbers), number=1),
)
