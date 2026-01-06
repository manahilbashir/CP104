"""
------------------------------------------------------------------------
check_isbn
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-30"
------------------------------------------------------------------------
"""
from functions import check_isbn

isbn = input("a string: ")

is_valid = check_isbn(isbn)

print(f"-> {is_valid}")