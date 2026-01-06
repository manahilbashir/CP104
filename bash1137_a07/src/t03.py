"""
------------------------------------------------------------------------
find_indexes
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-23"
------------------------------------------------------------------------
"""
from functions import find_indexes

numbers = [1, 2, 3, 4, 2, 5, 2]

target_number = 2

index_list = find_indexes(numbers, target_number)

print("Indexes of", target_number, "in", numbers, ":", index_list)