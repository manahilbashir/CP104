"""
------------------------------------------------------------------------
Interest
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-01-30"
------------------------------------------------------------------------
"""
principal = float(input("Principal: $"))
interest = float(input("Interest (%): "))
num_years = int(input("Number of years: "))
num_compound = int(input("Number of times interest compounded per year: "))

r = interest / 100

total = principal * (1+r/num_compound)**(num_compound*num_years)

print(f"Balance: ${total:.2f}")