"""Тесты для класса StringUtils.

Техники тест-дизайна, применённые в файле:
- классы эквивалентности (валидные/невалидные входы);
- анализ граничных значений (пустая строка, один символ, пробелы по краям);
- тестирование таблицы решений (комбинации вход/ожидаемый результат);
- негативные сценарии (None, число, несуществующая подстрока).

Запуск: pytest test_string_utils.py -v
"""

import pytest

from string_utils import StringUtils


class TestCapitalize:
    """capitalize: первая буква становится заглавной."""

    @pytest.mark.parametrize(
        "string, expected",
        [
            ("skypro", "Skypro"),          # типичный случай
            ("Skypro", "Skypro"),          # уже заглавная — идемпотентность
            ("SkyPro", "Skypro"),          # остальные буквы понижаются
            ("hello World", "Hello world"),  # регистр остального текста
            ("1skypro", "1skypro"),        # первый символ не буква
            ("ёшкин кот", "Ёшкин кот"),    # кириллица
            ("a", "A"),                    # один символ
            ("", ""),                      # пустая строка
            ("  skypro", "  skypro"),      # ведущие пробелы не трогаем
        ],
        ids=[
            "typical", "already_upper", "mixed_case", "multi_word",
            "non_letter_first", "cyrillic", "single_char", "empty",
            "leading_spaces_kept",
        ],
    )
    def test_capitalize_positive(self, string, expected):
        assert StringUtils().capitalize(string) == expected

    @pytest.mark.parametrize(
        "invalid_input",
        [None, 123, ["skypro"], 3.14],
        ids=["none", "int", "list", "float"],
    )
    def test_capitalize_negative_not_a_string(self, invalid_input):
        with pytest.raises(AttributeError):
            StringUtils().capitalize(invalid_input)


class TestTrim:
    """trim: удаление пробелов в начале и конце строки."""

    @pytest.mark.parametrize(
        "string, expected",
        [
            (" skypro", "skypro"),         # пример из документации
            ("  skypro", "skypro"),        # несколько ведущих пробелов
            ("skypro  ", "skypro"),        # хвостовые пробелы
            ("  skypro  ", "skypro"),      # пробелы с обеих сторон
            ("   ", ""),                   # строка из одних пробелов
            ("", ""),                      # пустая строка
            ("skypro", "skypro"),          # без пробелов — без изменений
            ("sky pro", "sky pro"),        # пробелы внутри строки сохраняются
            ("\t\nskypro\n", "skypro"),  # другие пробельные символы
        ],
        ids=[
            "leading", "multiple_leading", "trailing", "both_sides",
            "only_spaces", "empty", "no_spaces", "inner_spaces_kept",
            "tabs_and_newlines",
        ],
    )
    def test_trim_positive(self, string, expected):
        assert StringUtils().trim(string) == expected

    @pytest.mark.parametrize(
        "invalid_input",
        [None, 123, [" "]],
        ids=["none", "int", "list"],
    )
    def test_trim_negative_not_a_string(self, invalid_input):
        with pytest.raises(AttributeError):
            StringUtils().trim(invalid_input)


class TestContains:
    """contains: проверка наличия подстроки."""

    @pytest.mark.parametrize(
        "string, symbol, expected",
        [
            ("SkyPro", "S", True),         # первый символ
            ("SkyPro", "y", True),         # символ в середине
            ("SkyPro", "o", True),         # последний символ
            ("SkyPro", "ky", True),        # подстрока из нескольких символов
            ("SkyPro", "SkyPro", True),    # вся строка целиком
            ("SkyPro", "", True),          # пустая подстрока считается вхождением
            ("SkyPro", "sky", False),      # регистр учитывается
            ("", "S", False),              # поиск в пустой строке
        ],
        ids=[
            "first_char", "middle_char", "last_char", "substring",
            "full_string", "empty_substring", "case_sensitive",
            "empty_string",
        ],
    )
    def test_contains_positive(self, string, symbol, expected):
        assert StringUtils().contains(string, symbol) is expected

    def test_contains_negative_symbol_absent(self):
        assert StringUtils().contains("SkyPro", "U") is False

    @pytest.mark.parametrize(
        "invalid_input",
        [None, 123],
        ids=["none", "int"],
    )
    def test_contains_negative_not_a_string(self, invalid_input):
        with pytest.raises(TypeError):
            StringUtils().contains(invalid_input, "S")

    def test_contains_negative_symbol_is_none(self):
        with pytest.raises(TypeError):
            StringUtils().contains("SkyPro", None)


class TestDeleteSymbol:
    """delete_symbol: удаление всех вхождений подстроки."""

    @pytest.mark.parametrize(
        "string, symbol, expected",
        [
            ("SkyPro", "k", "SyPro"),      # пример из документации
            ("SkyPro", "Pro", "Sky"),      # пример из документации
            ("aabaa", "a", "b"),           # несколько вхождений
            ("SkyPro", "z", "SkyPro"),     # подстроки нет — строка не меняется
            ("aaa", "aaa", ""),            # удаление всей строки
            ("", "a", ""),                 # пустая исходная строка
            ("SkyPro", "", "SkyPro"),      # пустая подстрока — строка не меняется
            ("a a a", " ", "aaa"),         # удаление пробелов
        ],
        ids=[
            "single_char", "substring_doc", "multiple_occurrences",
            "not_found", "whole_string", "empty_source",
            "empty_substring", "spaces",
        ],
    )
    def test_delete_symbol_positive(self, string, symbol, expected):
        assert StringUtils().delete_symbol(string, symbol) == expected

    @pytest.mark.parametrize(
        "invalid_input",
        [None, 123],
        ids=["none", "int"],
    )
    def test_delete_symbol_negative_not_a_string(self, invalid_input):
        with pytest.raises(AttributeError):
            StringUtils().delete_symbol(invalid_input, "S")

    def test_delete_symbol_negative_symbol_is_none(self):
        with pytest.raises(TypeError):
            StringUtils().delete_symbol("SkyPro", None)
