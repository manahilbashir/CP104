"""
------------------------------------------------------------------------
Containers
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-01-26"
------------------------------------------------------------------------
"""

# Constants
PI = 3.14
# User input
diameter_base = float(input("Diameter of container base (cm): "))
height = float(input("Height of container (cm): "))
cost_material = float(input("Cost of material ($/cm^2): "))
num_containers = int(input("Number of containers: "))

# Calculations
radius = diameter_base / 2
surface_area_per_container = 2 * PI * radius * (radius + height)
total_surface_area = num_containers * surface_area_per_container
total_cost_one_container = surface_area_per_container * cost_material
total_cost_all_containers = total_surface_area * cost_material

# Output results
print(f'Surface Area of One Barrel: {surface_area_per_container:.2f} cm²')
print(f'Total Surface Area of all Barrels: {total_surface_area:.2f} cm²')
print(f'Total Cost of One Barrel: ${total_cost_one_container:.2f}')
print(f'Total Cost of all Barrels: ${total_cost_all_containers:.2f}')