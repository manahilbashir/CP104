"""
------------------------------------------------------------------------
Celsius to Fahrenheit
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-01-26"
------------------------------------------------------------------------
"""
FAHRENHEIT_FREEZING = 32
F_C_RATIO = 9 / 5

celsius = int(input("Temperature (C): "))

fahrenheit = F_C_RATIO * celsius + FAHRENHEIT_FREEZING
print(f"Temperature (F): {fahrenheit}")