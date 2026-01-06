"""
------------------------------------------------------------------------
date_extraction
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-17"
------------------------------------------------------------------------
"""
from functions import date_extraction

date_number_format = int(input("a date number in the format MMDDYYYY: "))

year, month, day = date_extraction(date_number_format)

print(f"-> {year} , {month} , {day}")