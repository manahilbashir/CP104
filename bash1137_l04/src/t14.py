"""
------------------------------------------------------------------------
time_values
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-09"
------------------------------------------------------------------------
"""
from functions import time_values

seconds = int(input("total seconds: "))

days, hours, minutes = time_values(seconds)

print(f"number of days in {seconds}: {days}")
print(f"number of hours in total_seconds {seconds}: {hours}")
print(f"number of minutes in total_seconds {seconds}: {minutes}")