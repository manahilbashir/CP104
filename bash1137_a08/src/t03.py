"""
------------------------------------------------------------------------
common_suffix
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-30"
------------------------------------------------------------------------
"""
from functions import common_suffix

str1 = input("first string for ending comparison: ")
str2 = input("second string for ending comparison: ")

suffix = common_suffix(str1, str2)

print(f"The suffix is -> {suffix}")