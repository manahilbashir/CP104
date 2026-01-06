"""
------------------------------------------------------------------------
hi_lo_game
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2023-03-15"
------------------------------------------------------------------------
"""
from functions import hi_lo_game

high = int(input("maximum random value: "))

count = hi_lo_game(high)

print(f"-> {count}")