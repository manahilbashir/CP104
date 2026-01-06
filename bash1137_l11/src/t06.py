"""
------------------------------------------------------------------------
matrix_stats
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-04-05"
------------------------------------------------------------------------
"""
from functions import matrix_stats

matrix = []

smallest, largest, total, average = matrix_stats(matrix)

print(f"Smallest: {smallest}, Largest: {largest}, Total: {total}, Average: {average}")

print()

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
    ]