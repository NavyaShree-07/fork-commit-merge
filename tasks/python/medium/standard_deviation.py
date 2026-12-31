"""Statistical algorithms: Variance and Standard Deviation.

This module provides functions for calculating variance and standard deviation
of a dataset, which are fundamental measures of statistical dispersion.
"""

from __future__ import annotations

from typing import Sequence


def variance(data: Sequence[float], *, sample: bool = True) -> float:
    """Calculate the variance of a dataset.

    Variance measures how far a set of numbers is spread out from their
    average value. It is the average of the squared differences from the Mean.

    Args:
        data: A sequence of numerical values.
        sample: If True (default), calculates sample variance using Bessel's
            correction (divides by n-1). If False, calculates population
            variance (divides by n).

    Returns:
        The variance of the dataset as a float.

    Raises:
        ValueError: If data contains fewer than 2 values (for sample variance)
            or fewer than 1 value (for population variance).

    Examples:
        >>> variance([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0])
        4.571428571428571
        >>> variance([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0], sample=False)
        4.0
        >>> variance([10.0, 10.0, 10.0, 10.0])
        0.0
        >>> variance([1.0, 2.0, 3.0, 4.0, 5.0])
        2.5
    """
    n = len(data)
    if n == 0:
        raise ValueError("Cannot calculate variance of empty sequence")
    if sample and n < 2:
        raise ValueError("Sample variance requires at least 2 data points")

    mean = sum(data) / n
    squared_diffs = [(x - mean) ** 2 for x in data]
    divisor = n - 1 if sample else n
    return sum(squared_diffs) / divisor


def standard_deviation(data: Sequence[float], *, sample: bool = True) -> float:
    """Calculate the standard deviation of a dataset.

    Standard deviation is the square root of variance. It measures the amount
    of variation or dispersion in a set of values. A low standard deviation
    indicates that values tend to be close to the mean, while a high standard
    deviation indicates that values are spread out over a wider range.

    Args:
        data: A sequence of numerical values.
        sample: If True (default), calculates sample standard deviation using
            Bessel's correction. If False, calculates population standard
            deviation.

    Returns:
        The standard deviation of the dataset as a float.

    Raises:
        ValueError: If data contains fewer than 2 values (for sample std dev)
            or fewer than 1 value (for population std dev).

    Examples:
        >>> standard_deviation([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0])
        2.138089935299395
        >>> standard_deviation([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0], sample=False)
        2.0
        >>> standard_deviation([10.0, 10.0, 10.0, 10.0])
        0.0
        >>> standard_deviation([1.0, 2.0, 3.0, 4.0, 5.0])
        1.5811388300841898
        >>> round(standard_deviation([1.0, 2.0, 3.0]), 10)
        1.0
    """
    import math

    var = variance(data, sample=sample)
    return math.sqrt(var)


if __name__ == "__main__":
    # Example usage
    sample_data = [2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]

    print(f"Data: {sample_data}")
    print(f"Sample Variance: {variance(sample_data):.4f}")
    print(f"Population Variance: {variance(sample_data, sample=False):.4f}")
    print(f"Sample Standard Deviation: {standard_deviation(sample_data):.4f}")
    print(f"Population Standard Deviation: {standard_deviation(sample_data, sample=False):.4f}")