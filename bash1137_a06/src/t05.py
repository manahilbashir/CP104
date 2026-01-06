"""
------------------------------------------------------------------------
sum_of_factors
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-16"
------------------------------------------------------------------------
"""
from functions import sum_of_factors

number = int(input("a positive integer: "))

total = sum_of_factors(number)

print(f"The sum of factors of {number} is -> {total}")