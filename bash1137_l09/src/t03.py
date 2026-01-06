"""
------------------------------------------------------------------------
parse_code
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-22"
------------------------------------------------------------------------
"""
from functions import parse_code

product_code = input("a valid product code: ")

pc, pi, pq = parse_code(product_code)

print(f"{pc},{pi},{pq}")