class StringUtils:
    """Класс с полезными утилитами для обработки и анализа строк."""

    def capitalize(self, string: str) -> str:
        """Принимает на вход текст, делает первую букву заглавной и возвращает этот же текст.

        Пример: `capitalize("skypro") -> "Skypro"`
        """
        return string.capitalize()

    def trim(self, string: str) -> str:
        """Принимает на вход текст и удаляет пробелы в начале и в конце, если они есть.

        Пример: `trim(" skypro") -> "skypro"`
        """
        return string.strip()

    def contains(self, string: str, symbol: str) -> bool:
        """Возвращает `True`, если строка содержит искомый символ, и `False` — если нет.

        Пример: `contains("SkyPro", "S") -> True`
        """
        return symbol in string

    def delete_symbol(self, string: str, symbol: str) -> str:
        """Удаляет все вхождения переданной подстроки из строки.

        Пример: `delete_symbol("SkyPro", "Pro") -> "Sky"`
        """
        return string.replace(symbol, "")
