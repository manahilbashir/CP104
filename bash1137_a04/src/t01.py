"""
------------------------------------------------------------------------
day_of_the_week
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-27"
------------------------------------------------------------------------
"""
from functions import day_of_the_week

day_num = int(input("Please enter a number between 1 and 7: "))

day = day_of_the_week(day_num)

print(f"The day of the week {day_num} is -> {day}")