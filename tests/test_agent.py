"""
Unit tests for AI Agent tool functions.
Run with: python -m pytest tests/ -v
"""

import json
import pytest
from agent import calculator, word_counter, reverse_string, list_to_uppercase, get_current_datetime


class TestCalculator:
    def test_basic_addition(self):
        assert calculator("2 + 2") == "4"

    def test_multiplication(self):
        assert calculator("6 * 7") == "42"

    def test_sqrt(self):
        assert calculator("sqrt(144)") == "12.0"

    def test_power(self):
        assert calculator("2 ** 10") == "1024"

    def test_complex_expression(self):
        result = float(calculator("sqrt(144) + 3 ** 2"))
        assert result == pytest.approx(21.0)

    def test_invalid_expression(self):
        result = calculator("__import__('os').system('ls')")
        assert "Error" in result


class TestWordCounter:
    def test_basic_count(self):
        result = json.loads(word_counter("Hello world"))
        assert result["words"] == 2
        assert result["characters"] == 11

    def test_sentence_count(self):
        result = json.loads(word_counter("Hello. World! How are you?"))
        assert result["sentences"] == 3

    def test_empty_string(self):
        result = json.loads(word_counter(""))
        assert result["words"] == 0
        assert result["characters"] == 0


class TestReverseString:
    def test_basic_reverse(self):
        assert reverse_string("hello") == "olleh"

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"

    def test_with_spaces(self):
        assert reverse_string("Hello World") == "dlroW olleH"

    def test_empty_string(self):
        assert reverse_string("") == ""


class TestListToUppercase:
    def test_basic(self):
        result = json.loads(list_to_uppercase(["hello", "world"]))
        assert result == ["HELLO", "WORLD"]

    def test_mixed_case(self):
        result = json.loads(list_to_uppercase(["hElLo", "WoRlD"]))
        assert result == ["HELLO", "WORLD"]

    def test_empty_list(self):
        result = json.loads(list_to_uppercase([]))
        assert result == []


class TestGetCurrentDatetime:
    def test_returns_string(self):
        result = get_current_datetime()
        assert isinstance(result, str)
        assert "UTC" in result

    def test_contains_date_format(self):
        result = get_current_datetime()
        # Should contain something like 2026-06-01
        import re
        assert re.search(r"\d{4}-\d{2}-\d{2}", result)
