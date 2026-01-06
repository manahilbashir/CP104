"""
------------------------------------------------------------------------
Discount
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-01-30"
------------------------------------------------------------------------
""" 
number = float(input("Enter number: "))
percent = float(input("Enter percent: "))

discount = percent / 100
total = discount * number 

print(f"A {percent:.1f} discount on {number:.1f} is {total:.1f}")
 
