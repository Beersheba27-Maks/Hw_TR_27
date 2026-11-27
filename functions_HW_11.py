from typing import Callable, Sequence


def __get_sorted_part[T, K](
    items: Sequence[T], i: int, key: Callable[[T], T | K]
) -> list[T]:
  result: list[T] = [items[i]]
  lim: int = len(items) - 1
  while i < lim and key(items[i]) <= key(items[i + 1]):  
    i += 1
    result.append(items[i])
  return result


def __get_sorted_parts[T, K](
    items: Sequence[T], key: Callable[[T], T | K]
) -> list[list[T]]:
  i = 0
  size = len(items)
  result: list[list[T]] = []
  while i < size:
    part = __get_sorted_part(items, i, key)
    result.append(part)
    i += len(part)
  return result


def __merge[T, K](
    left: list[T], right: list[T], key: Callable[[T], T | K]
) -> list[T]:
  res: list[T] = []
  i = j = 0
  while i < len(left) and j < len(right):
    if key(left[i]) <= key(right[j]):  
      res.append(left[i])
      i += 1
    else:
      res.append(right[j])
      j += 1
  res.extend(left[i:])
  res.extend(right[j:])
  return res


def __merge_in_pairs[T, K](
    sorted_parts: list[list[T]], key: Callable[[T], T | K]
) -> list[list[T]]:
  len_parts = len(sorted_parts)
  last_ind = len_parts - 1
  lim = last_ind if len_parts % 2 else len_parts
  result = [
      __merge(sorted_parts[i], sorted_parts[i + 1], key)
      for i in range(0, lim, 2)
  ]
  if lim == last_ind:
    result.append(sorted_parts[last_ind])
  return result


def __merge_parts[T, K](
    sorted_parts: list[list[T]], key: Callable[[T], T | K]
) -> list[T]:
  len_parts = len(sorted_parts)
  while len_parts > 1:
    sorted_parts = __merge_in_pairs(sorted_parts, key)
    len_parts = len(sorted_parts)
  return sorted_parts[0] if len_parts else []


def my_sorted[T, K](
    items: Sequence[T], /, *, key: Callable[[T], T | K] | None = None
) -> list[T]:
  """
    1. Creating list of already sorted by key parts from "items"
      (no additional sorting is required)
    2. Merge of all parts from the created above list  
    """
  if key is None:
    key = lambda a: a
  sorted_parts = __get_sorted_parts(items, key)
  return __merge_parts(sorted_parts, key)
