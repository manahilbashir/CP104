"""
------------------------------------------------------------------------
Charity Event Flyers
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-01-26"
------------------------------------------------------------------------
"""
flyers = int(input("Number of flyers: "))
volunteers = int(input("Number of volunteers: "))

total_flyers = flyers // volunteers

left_over = flyers % volunteers

print(f"Flyers per volunteer: {total_flyers}")
print(f"Flyers left over: {left_over}")