"""
------------------------------------------------------------------------
linear_search
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-15"
------------------------------------------------------------------------
"""
from functions import linear_search

values = list(map(float, input("Enter a list of values separated by commas: ").split(',')))

value = float(input("Enter a value to search for: "))

index = linear_search(values, value)

print(index)