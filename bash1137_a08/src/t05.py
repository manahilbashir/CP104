"""
------------------------------------------------------------------------
check_word_chain
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-30"
------------------------------------------------------------------------
"""
from functions import check_word_chain

words = ['apple', 'elephant', 'tiger', 'rabbit', 'tiger']

word_chain = check_word_chain(words)

print(f"The word chain {words} is -> {word_chain}")