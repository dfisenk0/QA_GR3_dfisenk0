"""
Математические тесты с использованием фикстуры.
"""
import pytest


def add_numbers(*args):
    """Складывает любое количество чисел."""
    return sum(args)


class TestAddition:
    """Тесты метода сложения add_numbers"""

    def test_add_two_positive(self):
        """Сложение двух простых положительных чисел"""
        assert add_numbers(2, 3) == 5
        assert add_numbers(10, 15) == 25

    def test_add_three_or_more_with_signs(self):
        """Сложение трёх и более чисел с разными знаками"""
        assert add_numbers(10, -5, 3) == 8
        assert add_numbers(-1, -2, -3) == -6
        assert add_numbers(100, -50, 25, -10) == 65

    def test_add_with_zeros(self):
        """Сложение чисел, включая нули"""
        assert add_numbers(5, 0, 3) == 8
        assert add_numbers(0, 0, 0) == 0
        assert add_numbers(1, 0, 2, 0, 3) == 6


class TestAdditionWithFixture:
    """Тесты с использованием параметризованной фикстуры"""

    def test_add_numbers_from_fixture(self, numbers_and_sum):
        """Проверка сложения с параметрами из фикстуры"""
        numbers, expected_sum = numbers_and_sum
        assert add_numbers(*numbers) == expected_sum
