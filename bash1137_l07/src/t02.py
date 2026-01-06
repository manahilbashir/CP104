"""
------------------------------------------------------------------------
power_of_two
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2020-04-20"
------------------------------------------------------------------------
"""
from functions import power_of_two

target = int(input("value to find nearest power of 2: "))

power = power_of_two(target)

print(f"Power of {target} -> {power}")