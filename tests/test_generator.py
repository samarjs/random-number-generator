import pytest
from rng import generator


def test_random_int_in_range():
    for _ in range(100):
        result = generator.random_int(1, 10)
        assert 1 <= result <= 10


def test_random_int_invalid_range():
    with pytest.raises(ValueError):
        generator.random_int(10, 1)


def test_random_list_unique():
    result = generator.random_list(1, 20, 10, unique=True)

    assert len(result) == len(set(result))


def test_seed_reproducibility():
    first = generator.random_int(1, 100, seed=42)
    second = generator.random_int(1, 100, seed=42)

    assert first == second


def test_random_string_length():
    result = generator.random_string(12)

    assert len(result) == 12