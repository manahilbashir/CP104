"""
------------------------------------------------------------------------
Date Extraction
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-10"
------------------------------------------------------------------------
"""
date = int(input("Enter a date in the format DDMMYYYY: "))

day = date // 1000000
month = (date // 10000) % 100
year = date % 10000

total = day * month * year

print(f"The reformatted date: {year}/{month:02d}/{day:02d}")