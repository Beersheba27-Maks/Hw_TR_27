from functions_HW_12 import (
    get_counts_strings,
    get_occurrences_counts,
    minMaxAvg,
    update_with_first_removing,
)
from unittest_print import print_results, print_test

print_test("minMaxAvg on empty list", {}, minMaxAvg([]))
print_test(
    "minMaxAvg on single element",
    {"min": 5, "max": 5, "avg": 5},
    minMaxAvg([5]),
)
print_test(
    "minMaxAvg on positive and negative numbers",
    {"min": -10, "max": 20, "avg": 4},
    minMaxAvg([-10, 1, 20, 5]),
)
print_test(
    "minMaxAvg rounding check",
    {"min": 1, "max": 4, "avg": 3},
    minMaxAvg([1, 3, 4]),
)


words_sample = ["lmn", "vs", "y", "y", "ab", "a", "lmn", "lmn"]
print_test("get_occurrences_counts on empty list", [], get_occurrences_counts([]))
print_test(
    "get_occurrences_counts on sample list",
    ["lmn=>3", "y=>2", "a=>1", "ab=>1", "vs=>1"],
    get_occurrences_counts(words_sample),
)


print_test("get_counts_strings on empty list", {}, get_counts_strings([]))
print_test(
    "get_counts_strings on sample list",
    {3: ["lmn"], 2: ["y"], 1: ["a", "ab", "vs"]},
    get_counts_strings(words_sample),
)


cache_test = {"a": 10, "b": 20, "c": 30}

update_with_first_removing(cache_test, ("a", 40), 3)
print_test(
    "update_with_first_removing updates existing key without removing",
    {"a": 40, "b": 20, "c": 30},
    cache_test,
)

update_with_first_removing(cache_test, ("d", 50), 3)
print_test(
    "update_with_first_removing removes oldest key when limit exceeded",
    {"b": 20, "c": 30, "d": 50},
    cache_test,
)

small_cache = {"x": 1}
update_with_first_removing(small_cache, ("y", 2), 3)
print_test(
    "update_with_first_removing adds when under limit",
    {"x": 1, "y": 2},
    small_cache,
)

print_results()
