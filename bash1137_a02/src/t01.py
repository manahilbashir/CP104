"""
------------------------------------------------------------------------
Annual Tax
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-10"
------------------------------------------------------------------------
"""
total_sales = float(input("Enter the total sales: $ "))

ANNUAL_TAX = 18.50 

total = total_sales * (ANNUAL_TAX / 100)

print("Projected Tax Report")
print("--------------------------")
print(f"Total sales:  $ {total_sales:,.2f}")
print(f"Annual tax:   % {ANNUAL_TAX:.2f}")
print("--------------------------")
print(f"Tax:          $ {total:,.2f}")
