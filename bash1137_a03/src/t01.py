"""
------------------------------------------------------------------------
footage_to_acres
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-17"
------------------------------------------------------------------------
"""
from functions import footage_to_acres

square_feet = float(input("area in square feet: "))

acres = footage_to_acres(square_feet)

print(f"footage to acres {square_feet} is -> {acres}")