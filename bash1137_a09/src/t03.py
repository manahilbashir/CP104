"""
------------------------------------------------------------------------
[program description]
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-04-06"
------------------------------------------------------------------------
"""
from functions import text_stats

# Original File
file = open("addresses.txt", "r", encoding="utf-8")
ucount, lcount, dcount, wcount, rcount = text_stats(file)
print(f"Upper-case letters: {ucount}")
print(f"Lower-case letters: {lcount}")
print(f"Digits: {dcount}")
print(f"White-space characters: {wcount}")
print(f"Remaining characters: {rcount}")
print()

# Test File with other values
file2 = open("addresses2.txt", "r", encoding="utf-8")
ucount, lcount, dcount, wcount, rcount = text_stats(file2)
print(f"Upper-case letters: {ucount}")
print(f"Lower-case letters: {lcount}")
print(f"Digits: {dcount}")
print(f"White-space characters: {wcount}")
print(f"Remaining characters: {rcount}")
print()

# Empty File
file3 = open("empty.txt", "r", encoding="utf-8")
ucount, lcount, dcount, wcount, rcount = text_stats(file3)
print(f"Upper-case letters: {ucount}")
print(f"Lower-case letters: {lcount}")
print(f"Digits: {dcount}")
print(f"White-space characters: {wcount}")
print(f"Remaining characters: {rcount}")