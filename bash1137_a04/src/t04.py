"""
------------------------------------------------------------------------
colour_mix
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-27"
------------------------------------------------------------------------
"""
from functions import colour_mix

rgb_colour1 = input("First colour: ")
rgb_colour2 = input("Second colour: ")

rgb_colour = colour_mix(rgb_colour1, rgb_colour2)

print(f"The colour mix of {rgb_colour1} and {rgb_colour2} is -> {rgb_colour}")