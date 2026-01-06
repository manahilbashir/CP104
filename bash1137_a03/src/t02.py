"""
------------------------------------------------------------------------
lawn_mowing
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-17"
------------------------------------------------------------------------
"""
from functions import lawn_mowing

width = float(input("width of a lawn in metres: "))
length = float(input("length of a lawn in metres: "))
speed = float(input("square metres cut per minute: "))

time = lawn_mowing(width, length, speed)

print(f"The time it takes to mow the lawn is -> {time}")