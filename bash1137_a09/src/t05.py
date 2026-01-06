"""
------------------------------------------------------------------------
student_data
------------------------------------------------------------------------
Author: Manahil Bashir
ID: 169061137
Email: bash1137@wlu.ca
__updated__ = "2024-04-06"
------------------------------------------------------------------------
"""
from functions import student_data

file = open("students.txt", "r", encoding="utf-8")
l_id, h_id, avg = student_data(file)
print(f"Lowest Mark Student ID: {l_id}")
print(f"Highest Mark Student ID: {h_id}")
print(f"Average Mark: {avg}")
print()

file = open("students2.txt", "r", encoding="utf-8")
l_id, h_id, avg = student_data(file)
print(f"Lowest Mark Student ID: {l_id}")
print(f"Highest Mark Student ID: {h_id}")
print(f"Average Mark: {avg}")
print()

file = open("empty.txt", "r", encoding="utf-8")
l_id, h_id, avg = student_data(file)
print(f"Lowest Mark Student ID: {l_id}")
print(f"Highest Mark Student ID: {h_id}")
print(f"Average Mark: {avg}")