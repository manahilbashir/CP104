"""
------------------------------------------------------------------------
Shed Material
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-10"
------------------------------------------------------------------------
"""
length = float(input("Foundation length (m): "))
width = float(input("Foundation width (m): "))
height = float(input("Foundation height (m): "))
wall_height = float(input("Wall height (m): "))
cost_concrete = float(input("Cost of concrete ($/m^3): "))
cost_bricks = float(input("Cost of bricks ($/m^2): "))

concrete_foundation = length * width * height
cost_c = cost_concrete * length * width * height
brick_wall = 2 * (wall_height * length + wall_height * width)
cost_b = brick_wall * cost_bricks
total = cost_c + cost_b

print(f"Concrete needed for foundation (m^3): {concrete_foundation:.2f}")
print(f"Cost of concrete: $ {cost_c:,.2f}")
print(f"Bricks needed for walls (m^2): {brick_wall:.2f}")
print(f"Cost of bricks: $ {cost_b:,.2f}")
print(f"Total cost: $ {total:,.2f}")
