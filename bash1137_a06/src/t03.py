"""
------------------------------------------------------------------------
interest_data
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-03-16"
------------------------------------------------------------------------
"""
from functions import interest_data

principal_amount = float(input("original value of a loan: "))
interest_rate = float(input("yearly interest interest_rate as a %: "))
payment = float(input("the monthly payment: "))

interest_data(principal_amount, interest_rate, payment)

print(f"The interest data is -> {interest_data}")