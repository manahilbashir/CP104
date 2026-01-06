"""
------------------------------------------------------------------------
password_strength
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-22"
------------------------------------------------------------------------
"""
from functions import password_strength

password = input("the password to be checked: ")

password_strength(password)

print(f"{password_strength}")