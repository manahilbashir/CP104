"""
------------------------------------------------------------------------
get_weekday_name
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2020-04-20"
------------------------------------------------------------------------
"""
from functions import get_weekday_name

d = int(input("day of week number: "))

name = get_weekday_name(d)

print(f"The weekday name is {name}")