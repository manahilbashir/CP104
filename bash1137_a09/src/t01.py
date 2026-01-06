"""
------------------------------------------------------------------------
file_header
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-04-06"
------------------------------------------------------------------------
"""
from functions import file_header

# Printing 5 Lines
file_handle = open("mnm.txt", "r", encoding="utf-8")
file_header(file_handle, 5)

print() 

# Printing No Lines

file_handle = open("mnm.txt", "r", encoding="utf-8")
file_header(file_handle, 0)

print()

# Printing too many lines

file_handle = open("mnm.txt", "r", encoding="utf-8")
file_header(file_handle, 28)

print()