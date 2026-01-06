"""
------------------------------------------------------------------------
is_prime_number
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-16"
------------------------------------------------------------------------
"""
from functions import is_prime_number

number = int(input("Enter a number to check if it's prime: "))

is_prime = is_prime_number(number)

print(f"The prime number is -> {is_prime}")