"""
------------------------------------------------------------------------
file_copy
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-29"
------------------------------------------------------------------------
"""
from functions import file_copy

fh = open("words.txt", "r", encoding="utf-8")

fh2 = open("new_words.txt", "w", encoding="utf-8")

file_copy(fh, fh2)