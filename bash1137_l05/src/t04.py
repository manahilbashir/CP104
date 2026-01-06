"""
------------------------------------------------------------------------
closest
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-16"
------------------------------------------------------------------------
"""
from functions import closest

target = float(input("the target value: "))
v1 = float(input("first comparison value: "))
v2 = float(input("second comparison value: "))

result = closest(target, v1, v2)

print(f"closest -> {result}")