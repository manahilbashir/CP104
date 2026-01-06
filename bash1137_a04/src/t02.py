"""
------------------------------------------------------------------------
pollution_level
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-27"
------------------------------------------------------------------------
"""
from functions import pollution_level

air_quality_index = int(input("Enter AQI: "))

pollution = pollution_level(air_quality_index)

print(f"The pollution level of {air_quality_index} is -> {pollution}")