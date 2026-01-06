"""
------------------------------------------------------------------------
pay_raise
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-16"
------------------------------------------------------------------------
"""
from functions import pay_raise

status = input("employment type (F for Full Time, P for Part Time): ")
years = int(input("number of years employed: "))
salary = float(input("current salary: "))

new_salary = pay_raise(status, years, salary)

print(f"employee's new salary is -> {new_salary:.2f}")