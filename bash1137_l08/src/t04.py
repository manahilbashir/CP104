"""
------------------------------------------------------------------------
generate_integer_list
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-15"
------------------------------------------------------------------------
"""
from functions import generate_integer_list

n = int(input("number of values to generate: "))
low = int(input("low value range: "))
high = int(input("high value range: "))

values = generate_integer_list(n, low, high)

print(f"The list is {values}")