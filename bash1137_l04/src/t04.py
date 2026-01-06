"""
------------------------------------------------------------------------
square_pyramid
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-09"
------------------------------------------------------------------------
"""
from functions import square_pyramid

base = float(input("length of the base of the pyramid: "))
height = float(input("perpendicular height of the pyramid: "))

sh, area, vol = square_pyramid(base, height)

print(f"square pyramid: {sh,area,vol}")