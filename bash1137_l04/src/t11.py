"""
------------------------------------------------------------------------
slope
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-09"
------------------------------------------------------------------------
"""
from functions import slope

x1 = float(input("x coordinate of first point on a graph: "))
y1 = float(input("y coordinate of first point on a graph: "))
x2 = float(input("x coordinate of second point on a graph: "))
y2 = float(input("y coordinate of second point on a graph: "))

slp = slope(x1, y1, x2, y2)

print(f"slope of the line through (x1,y1) and (x2,y2): {slp}")