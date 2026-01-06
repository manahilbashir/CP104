"""
------------------------------------------------------------------------
min_search
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-15"
------------------------------------------------------------------------
"""
from functions import min_search

values = [int(x) for x in input("Enter a list of values separated by spaces: ").split()]

indexes = min_search(values)

print(indexes)
