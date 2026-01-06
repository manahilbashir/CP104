"""
------------------------------------------------------------------------
number_stats
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-29"
------------------------------------------------------------------------
"""
from functions import number_stats

fh = open("numbers.txt", "r", encoding="utf-8")

print(number_stats(fh))