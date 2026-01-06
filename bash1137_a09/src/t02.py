"""
------------------------------------------------------------------------
extract_integers
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-04-06"
------------------------------------------------------------------------
"""
from functions import extract_integers

# numbers file original
file = open("numbers.txt", "r", encoding="utf-8")
print(extract_integers(file))
print()

# mixed numbers file
file2 = open("numbers2.txt", "r", encoding="utf-8")
print(extract_integers(file2))
print()

# empty file
file3 = open("empty.txt", "r", encoding="utf-8")
print(extract_integers(file3))
print()