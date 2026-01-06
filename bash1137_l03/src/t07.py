"""
------------------------------------------------------------------------
Meals
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-01-30"
------------------------------------------------------------------------
"""
breakfast = float(input("Enter cost of breakfast: "))
lunch = float(input("Enter cost of lunch: "))
supper = float(input("Enter cost of supper: "))

total = breakfast + lunch + supper 

print("Meal        Cost")
print(f"Breakfast   ${breakfast:>6.2f}")
print(f"Lunch       ${lunch:>6.2f}")
print(f"Supper      ${supper:>6.2f}")
print(f"Total       ${total:>6.2f}")
