"""
------------------------------------------------------------------------
total_change
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-09"
------------------------------------------------------------------------
"""
from functions import total_change

nickels = int(input("number of nickels: "))
dimes = int(input("number of dimes: "))
quarters = int(input("number of quarters: "))
loonies = int(input("number of loonies: "))
toonies = int(input("number of toonies: "))

total = total_change(nickels, dimes, quarters,
        loonies, toonies)

print(f"total value of coins: {total:.2f}")