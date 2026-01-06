"""
------------------------------------------------------------------------
validate_code
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-22"
------------------------------------------------------------------------
"""
from functions import validate_code

product_code = input("a product code: ")

category, digits, qualifiers = validate_code(product_code)

print(f"{category},{digits},{qualifiers}")
