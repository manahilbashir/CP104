"""
------------------------------------------------------------------------
count_digits
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-16"
------------------------------------------------------------------------
"""
from functions import count_digits

number = int(input("an integer: "))

digits = count_digits(number)

print(f"The count digits of {number} is -> {digits}")