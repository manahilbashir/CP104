"""
------------------------------------------------------------------------
BMI calculation
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-01-26"
------------------------------------------------------------------------
"""

height = float(input("Enter your height (m): "))
weight = float(input("Enter your weight (kg): "))
upper_limit_BMI = int(input("Enter your upper limit BMI (23 if you are from South East Asia and Southern China, 25 for everyone else): "))

bmi = weight / height ** 2
bmi_prime = bmi / upper_limit_BMI

print(f"Body Mass Index (kg/m^2): {bmi}")
print(f"BMI Prime: {bmi_prime}")
