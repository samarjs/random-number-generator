import pytest
from rng import generator


def test_random_int_in_range():
    for _ in range(100):
        result = generator.random_int(1, 10)
        assert 1 <= result <= 10


def test_random_int_invalid_range():
    with pytest.raises(ValueError):
        generator.random_int(10, 1)


def test_random_float_in_range():
    for _ in range(100):
        result = generator.random_float(1, 10)
        assert 1 <= result <= 10


def test_random_float_precision():
    result = generator.random_float(1, 10, precision=3)
    decimal_places = len(str(result).split(".")[1]) if "." in str(result) else 0
    assert decimal_places <= 3


def test_random_list_count():
    result = generator.random_list(1, 20, 10)
    assert len(result) == 10


def test_random_list_unique():
    result = generator.random_list(1, 20, 10, unique=True)

    assert len(result) == len(set(result))


def test_random_choice():
    items = ["apple", "banana", "cherry"]
    result = generator.random_choice(items)

    assert result in items


def test_seed_reproducibility():
    first = generator.random_int(1, 100, seed=42)
    second = generator.random_int(1, 100, seed=42)

    assert first == second


def test_random_string_length():
    result = generator.random_string(12)

    assert len(result) == 12


def test_random_string_characters():
    result = generator.random_string(100)

    assert all(character.isascii() and character.isalnum() for character in result)