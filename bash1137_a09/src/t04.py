"""
------------------------------------------------------------------------
add_numbers
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-04-06"
------------------------------------------------------------------------
"""
from functions import add_numbers

fileread = open("wilde.txt", "r", encoding="utf-8")
filewrite = open("wildewrite.txt", "w", encoding="utf-8")
add_numbers(fileread, filewrite)
print("Success")
print()

fileread2 = open("wilde2.txt", "r", encoding="utf-8")
filewrite2 = open("wildewrite2.txt", "w", encoding="utf-8")
add_numbers(fileread2, filewrite2)
print("Success")
print()

fileread3 = open("empty.txt", "r", encoding="utf-8")
filewrite3 = open("wildewrite3.txt", "w", encoding="utf-8")
add_numbers(fileread3, filewrite3)
print("Success")
print()