"""
------------------------------------------------------------------------
magic_date
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-16"
------------------------------------------------------------------------
"""
from functions import magic_date

day = int(input("numeric day: "))
month = int(input("numeric month: "))
year = int(input("numeric two-digit year: "))

magic = magic_date(day, month, year)

print(f"Magic date is -> {magic}")


