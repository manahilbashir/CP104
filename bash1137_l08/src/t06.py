"""
------------------------------------------------------------------------
list_stats
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-15"
------------------------------------------------------------------------
"""
from functions import list_stats

values_str = input("Enter a list of values separated by commas: ")
values = [float(x) for x in values_str.split(",")]

smallest, largest, total, average = list_stats(values)

print(f"{smallest},{largest},{total},{average}")