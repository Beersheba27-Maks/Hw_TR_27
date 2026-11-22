import functions_HW_10 as functions


sorted_nums = [-20, -10, -5, 0, 3, 5, 10, 15, 20, 30]

print(f"get_all_range normal range(-10, 15):\n  expected - {[-10, -5, 0, 3, 5, 10]}\n  actual   - {functions.get_all_range(sorted_nums, range(-10, 15))}\n")
print(f"get_all_range empty range(10, 5):\n  expected - {[]}\n  actual   - {functions.get_all_range(sorted_nums, range(10, 5))}\n")
print(f"get_all_range None (default):\n  expected - {sorted_nums}\n  actual   - {functions.get_all_range(sorted_nums)}\n")

print(f"get_all_not_in_range range(-10, 15):\n  expected - {[-20, 15, 20, 30]}\n  actual   - {functions.get_all_not_in_range(sorted_nums, range(-10, 15))}\n")
print(f"get_all_not_in_range empty range(5, 5):\n  expected - {sorted_nums}\n  actual   - {functions.get_all_not_in_range(sorted_nums, range(5, 5))}\n")


unsorted_nums = [12, -3, 25, 0, -18, 7, 4, 19, -1, 8, 3]
print(f"my_sorted default:\n  expected - {sorted(unsorted_nums)}\n  actual   - {functions.my_sorted(unsorted_nums)}\n")
print(f"my_sorted key=abs:\n  expected - {sorted(unsorted_nums, key=abs)}\n  actual   - {functions.my_sorted(unsorted_nums, key=abs)}\n")

words = ["banana", "fig", "apple", "kiwi", "pear", "plum", "grape"]
print(f"my_sorted strings by len:\n  expected - {sorted(words, key=len)}\n  actual   - {functions.my_sorted(words, key=len)}\n")
