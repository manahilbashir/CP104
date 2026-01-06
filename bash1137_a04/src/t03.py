"""
------------------------------------------------------------------------
largest_product
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-27"
------------------------------------------------------------------------
"""
from functions import largest_product

val1 = float(input("First value: "))
val2 = float(input("Second value: "))
val3 = float(input("Third value: "))

product = largest_product(val1, val2, val3)

print(f"The largest product of {val1},{val2},{val3} is -> {product:.0f}")