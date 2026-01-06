"""
------------------------------------------------------------------------
roman_numeral
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-16"
------------------------------------------------------------------------
"""
from functions import roman_numeral

n = int(input("number to convert to Roman numerals: "))

numeral = roman_numeral(n)

print(f"The roman numeral version of {n} is -> {numeral}")