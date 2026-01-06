"""
------------------------------------------------------------------------
fraction_multiplier
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-17"
------------------------------------------------------------------------
"""
from functions import fraction_multiplier

number1 = int(input("Numerator 1: "))
denom1 = int(input("Denominator 1: "))
number2 = int(input("Numerator 2: "))
denom2 = int(input("Denominator 2: "))

num, denom, product = fraction_multiplier(number1, denom1, number2, denom2)

print(f"The product is -> {num,denom,product}")