import pytest

from string_utils import StringUtils


@pytest.fixture
def utils():
    return StringUtils()


# ==================== capitalize ====================

class TestCapitalize:

    # Позитивные тесты

    def test_capitalize_first_letter_lower(self, utils):
        """Строка со строчной первой буквой -> первая буква заглавная"""
        assert utils.capitalize("skypro") == "Skypro"

    def test_capitalize_first_letter_upper(self, utils):
        """Строка уже с заглавной первой буквой -> результат не меняется"""
        assert utils.capitalize("Skypro") == "Skypro"

    def test_capitalize_all_upper(self, utils):
        """Строка целиком в верхнем регистре -> первая буква остаётся заглавной"""
        assert utils.capitalize("SKYPRO") == "SKYPRO"

    def test_capitalize_empty_string(self, utils):
        """Пустая строка -> возвращается пустая строка"""
        assert utils.capitalize("") == ""

    def test_capitalize_single_char(self, utils):
        """Строка из одного символа -> заглавная буква"""
        assert utils.capitalize("s") == "S"

    def test_capitalize_with_leading_space(self, utils):
        """Первый символ — пробел: capitalize не меняет пробел, буква после него остаётся строчной"""
        assert utils.capitalize(" skypro") == " skypro"

    # Негативные тесты

    def test_capitalize_number_input(self, utils):
        """Передача числа вместо строки -> TypeError"""
        with pytest.raises(TypeError):
            utils.capitalize(1234)

    def test_capitalize_none_input(self, utils):
        """Передача None вместо строки -> TypeError"""
        with pytest.raises(TypeError):
            utils.capitalize(None)


# ==================== trim ====================

class TestTrim:

    # Позитивные тесты

    def test_trim_leading_spaces(self, utils):
        """Пробелы в начале строки удаляются"""
        assert utils.trim("   skypro") == "skypro"

    def test_trim_no_spaces(self, utils):
        """Строка без пробелов в начале -> возвращается без изменений"""
        assert utils.trim("skypro") == "skypro"

    def test_trim_spaces_only_in_middle(self, utils):
        """Пробелы в середине строки не удаляются"""
        assert utils.trim("sky pro") == "sky pro"

    def test_trim_trailing_spaces_kept(self, utils):
        """Пробелы в конце строки не удаляются (метод чистит только начало)"""
        assert utils.trim("skypro   ") == "skypro   "

    # Негативные тесты (крайние случаи)

    def test_trim_all_spaces(self, utils):
        """Строка только из пробелов -> возвращается пустая строка"""
        assert utils.trim("   ") == ""

    def test_trim_empty_string(self, utils):
        """Пустая строка -> возвращается пустая строка"""
        assert utils.trim("") == ""

    def test_trim_number_input(self, utils):
        """Передача числа вместо строки -> AttributeError (у числа нет startswith для ' ')"""
        with pytest.raises(AttributeError):
            utils.trim(1234)

    def test_trim_none_input(self, utils):
        """Передача None вместо строки -> AttributeError"""
        with pytest.raises(AttributeError):
            utils.trim(None)


# ==================== contains ====================

class TestContains:

    # Позитивные тесты

    def test_contains_symbol_present(self, utils):
        """Символ есть в строке -> True"""
        assert utils.contains("SkyPro", "S") is True

    def test_contains_symbol_absent(self, utils):
        """Символа нет в строке -> False"""
        assert utils.contains("SkyPro", "U") is False

    def test_contains_substring(self, utils):
        """Метод работает и с подстрокой (использует index)"""
        assert utils.contains("SkyPro", "Pro") is True

    def test_contains_case_sensitive(self, utils):
        """Поиск чувствителен к регистру"""
        assert utils.contains("SkyPro", "s") is False

    def test_contains_empty_string_search(self, utils):
        """Пустая подстрока всегда считается найденной"""
        assert utils.contains("SkyPro", "") is True

    # Негативные тесты (крайние случаи)

    def test_contains_on_empty_string(self, utils):
        """Поиск символа в пустой строке -> False"""
        assert utils.contains("", "S") is False

    def test_contains_empty_string_empty_symbol(self, utils):
        """Пустая строка и пустой символ -> True ("" in "" == True)"""
        assert utils.contains("", "") is True

    def test_contains_number_input(self, utils):
        """Передача числа вместо строки -> TypeError"""
        with pytest.raises(TypeError):
            utils.contains(1234, "1")


# ==================== delete_symbol ====================

class TestDeleteSymbol:

    # Позитивные тесты

    def test_delete_single_symbol(self, utils):
        """Удаление одного символа"""
        assert utils.delete_symbol("SkyPro", "k") == "SyPro"

    def test_delete_substring(self, utils):
        """Удаление подстроки"""
        assert utils.delete_symbol("SkyPro", "Pro") == "Sky"

    def test_delete_multiple_occurrences(self, utils):
        """Удаляются все вхождения символа"""
        assert utils.delete_symbol("Hello world", "l") == "Heo word"

    def test_delete_symbol_absent(self, utils):
        """Символа нет в строке -> строка возвращается без изменений"""
        assert utils.delete_symbol("SkyPro", "Z") == "SkyPro"

    def test_delete_spaces(self, utils):
        """Удаление пробелов"""
        assert utils.delete_symbol("Sky Pro", " ") == "SkyPro"

    # Негативные тесты (крайние случаи)

    def test_delete_symbol_empty_string(self, utils):
        """Пустая строка -> возвращается пустая строка"""
        assert utils.delete_symbol("", "k") == ""

    def test_delete_symbol_whole_string(self, utils):
        """Удаляемая подстрока совпадает со всей строкой -> пустая строка"""
        assert utils.delete_symbol("SkyPro", "SkyPro") == ""

    def test_delete_symbol_empty_symbol(self, utils):
        """Удаление пустой подстроки не меняет строку"""
        assert utils.delete_symbol("SkyPro", "") == "SkyPro"

    def test_delete_symbol_number_input(self, utils):
        """Передача числа вместо строки -> TypeError"""
        with pytest.raises(TypeError):
            utils.delete_symbol(1234, "1")
