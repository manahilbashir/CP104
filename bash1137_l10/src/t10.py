"""
------------------------------------------------------------------------
count_frequency_word
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-29"
------------------------------------------------------------------------
"""
from functions import count_frequency_word

fh = open("words.txt", "r", encoding="utf-8")

word = " "

print(count_frequency_word(fh, word))