"""
------------------------------------------------------------------------
insert_spaces
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-30"
------------------------------------------------------------------------
"""
from functions import insert_spaces

sentence = input("Write a sentence: ")

spaced = insert_spaces(sentence)

print(f"The sentence {sentence} is -> {spaced}")