import pytest
from prime import count_primes


@pytest.mark.parametrize("n, expected", [
    (10, 4),
    (1, 0),
    (0, 0),
    (2, 0),
    (3, 1),
    (20, 8),
    (100, 25),
])
def test_count_primes_positive_cases(n, expected):
    assert count_primes(n) == expected

@pytest.mark.parametrize("n", [
    -1,
    -10,
])
def test_count_primes_negative_input(n):
    assert count_primes(n) == 0
