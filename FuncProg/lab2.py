# Lab 2+3) 9b5a5dd410d6fcdabd93ff0b48e007fec906482e4b3ca44c5622d482254caa55
import re
from collections import Counter
from typing import Optional

def split_words(text: str) -> list[str]:
    return re.findall(r"[a-zA-Zа-яА-ЯёЁ0-9]+", text.lower())

def count_word_frequencies(words: list[str]) -> dict[str, int]:
    return dict(Counter(words))

def top_word(freq: dict[str, int]) -> Optional[str]:
    return max(freq, key=freq.get) if freq else None

TEXTINPUT = """Мы хотели пить, не было воды
Мы хотели света, не было звезды
Мы выходили под дождь
И пили воду из луж
Мы хотели песен, не было слов
Мы хотели спать, не было снов
Мы носили траур, оркестр играл туш"""

EMPTYINPUT = ""

print("Текст на вводе:\n", TEXTINPUT, '\n', sep='')
print("Вывод ф-ции split_words():\n", split_words(TEXTINPUT), '\n', sep='')
print("Вывод ф-ции count_word_frequencies():\n", count_word_frequencies(split_words(TEXTINPUT)), '\n', sep='')
print("Вывод ф-ции top_word():\n", top_word(count_word_frequencies(split_words(TEXTINPUT))), '\n', sep='')
print("Вывод ф-ции top_word() при пустом вводе:\n", top_word(count_word_frequencies(split_words(EMPTYINPUT))), sep='')
