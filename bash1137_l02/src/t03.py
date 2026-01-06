"""
------------------------------------------------------------------------
Dog Grooming
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-01-26"
------------------------------------------------------------------------
"""
LARGE_DOG = 75
SMALL_DOG = 50

large_dogs = int(input("Enter the number of large dogs groomed: "))
small_dogs = int(input("Enter the number of small dogs groomed: "))

total_large = LARGE_DOG*large_dogs
total_small = SMALL_DOG*small_dogs

total = total_large + total_small 

print(f"Total earned for the day: $ {total}")