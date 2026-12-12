def sum_of_squares(n: int) -> int:
    """Return the sum of squares from 1 to n."""
    if n < 0:
        raise ValueError('n must be non-negative')
    return sum(i * i for i in range(1, n + 1))
