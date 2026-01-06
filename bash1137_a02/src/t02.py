"""
------------------------------------------------------------------------
Digits
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-10"
------------------------------------------------------------------------
"""
digit = int(input("Enter a positive digit number: "))

first_digit = digit // 10
second_digit = digit % 10

product = first_digit * second_digit

print(f"The product of the digits of {digit} is {product}")