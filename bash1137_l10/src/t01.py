"""
------------------------------------------------------------------------
customer_record
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-29"
------------------------------------------------------------------------
"""
from functions import customer_record

fh = open("customers.txt", "r", encoding="utf-8")

print(customer_record(fh, 9))
