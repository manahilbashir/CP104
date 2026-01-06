"""
------------------------------------------------------------------------
Mortgage Payment
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-04-26"
------------------------------------------------------------------------
"""
principal_amount = int(input("Mortgage principal ($): "))
num_years = float(input("Number of years: "))
yearly_ir = float(input("Yearly interest rate (%): "))

ir = yearly_ir / 100 / 12
total_payments = num_years * 12

total = principal_amount * ir * (1 + ir) ** total_payments / (((1 + ir) ** total_payments) - 1)

print(f"The monthly payments are: $ {total}")