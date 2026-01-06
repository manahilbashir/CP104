"""
------------------------------------------------------------------------
check_sorted
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-23"
------------------------------------------------------------------------
"""
from functions import check_sorted

numbers = [1, 2, 3, 5, 4, 6]

in_order, index = check_sorted(numbers)

print("Is sorted:", in_order)

print("Index of first value not in order:", index)