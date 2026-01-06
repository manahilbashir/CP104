"""
------------------------------------------------------------------------
text_analyze
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-22"
------------------------------------------------------------------------
"""
from functions import text_analyze

txt = input("the text to be analyzed: ")

uppr, lowr, dgts, whtspc = text_analyze(txt)

print(f"{uppr},{lowr},{dgts},{whtspc}")