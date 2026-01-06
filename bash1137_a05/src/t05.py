"""
------------------------------------------------------------------------
range_total
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-09"
------------------------------------------------------------------------
"""
from functions import range_total

start = int(input("the range start value: "))
increment = int(input("the range increment: "))
count = int(input("the number of values in the range: "))

total = range_total(start, increment, count)

print(f"The total range is -> {total}")