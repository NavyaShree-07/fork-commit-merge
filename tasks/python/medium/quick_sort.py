"""Quick Sort algorithm implementation."""

from __future__ import annotations
from typing import Sequence, List, TypeVar

T = TypeVar("T")


def quick_sort(arr: Sequence[T]) -> List[T]:
    """Sort a sequence using the Quick Sort algorithm.

    Examples:
        >>> quick_sort([64, 34, 25, 12, 22, 11, 90])
        [11, 12, 22, 25, 34, 64, 90]
    """
    if len(arr) <= 1:
        return list(arr)
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)
