"""
------------------------------------------------------------------------
Dividing
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-02-10"
------------------------------------------------------------------------
"""
piece_cake = int(input("Number of pieces of cake: "))
num_party = int(input("Number of party-goers: "))

cake_per_party = piece_cake // num_party
left_over = piece_cake % num_party

print(f"Pieces of cake per party-goer: {cake_per_party}")
print(f"Pieces of cake left over: {left_over}")