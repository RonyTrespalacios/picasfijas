"""Tests para las funciones del juego Picas y Filas (TDD)."""
import pytest
from src.utils import generate_number, validate_num, compare_nums


class TestGenerateNumber:
    """Tests para generate_number(): número secreto de 4 dígitos sin repetición."""

    def test_returns_string(self):
        result = generate_number()
        assert isinstance(result, str)

    def test_returns_length_4(self):
        result = generate_number()
        assert len(result) == 4

    def test_all_characters_are_digits(self):
        result = generate_number()
        assert result.isdigit()
        assert all(c in "0123456789" for c in result)

    def test_no_repeated_digits(self):
        result = generate_number()
        assert len(result) == len(set(result))


class TestValidateNum:
    """Tests para validate_num(): validar que la entrada sea exactamente 4 dígitos."""

    def test_valid_4_digits_returns_true(self):
        assert validate_num("1234") is True
        assert validate_num("0123") is True
        assert validate_num("9876") is True

    def test_exactly_4_digits_required(self):
        assert validate_num("123") is False
        assert validate_num("12") is False
        assert validate_num("12345") is False
        assert validate_num("") is False

    def test_repeated_digits_returns_false(self):
        assert validate_num("1123") is False
        assert validate_num("1212") is False
        assert validate_num("9999") is False

    def test_non_numeric_returns_false(self):
        assert validate_num("12a4") is False
        assert validate_num("1 34") is False
        assert validate_num("12-4") is False

    def test_none_returns_false(self):
        assert validate_num(None) is False


class TestCompareNums:
    """Tests para compare_nums(secret, guess): devuelve (fijas, picas)."""

    def test_exact_match_returns_4_fijas_0_picas(self):
        assert compare_nums("1234", "1234") == (4, 0)

    def test_no_match_returns_0_fijas_0_picas(self):
        assert compare_nums("1234", "5678") == (0, 0)

    def test_only_fijas(self):
        assert compare_nums("1234", "1204") == (3, 0)
        assert compare_nums("1234", "1235") == (3, 0)

    def test_only_picas(self):
        assert compare_nums("1234", "4321") == (0, 4)
        assert compare_nums("0123", "3210") == (0, 4)

    def test_mix_fijas_and_picas(self):
        assert compare_nums("1234", "1243") == (2, 2)
        assert compare_nums("1234", "2134") == (2, 2)

    def test_one_fija_three_picas(self):
        # secreto 1234, intento 1342: 1 en pos 0 (fija); 2, 3 y 4 están en otra pos (picas)
        assert compare_nums("1234", "1342") == (1, 3)
