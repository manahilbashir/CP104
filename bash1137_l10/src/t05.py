"""
------------------------------------------------------------------------
customer_append
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-29"
------------------------------------------------------------------------
"""
from functions import customer_append

fh = open("customers.txt", "a", encoding="utf-8")

fields = ['21211', 'Mike', 'Bangar', 142.69, '2005-05-29']

customer_append(fh, fields)