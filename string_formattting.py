"""
CP1404/CP5632 - Practical
Various examples of using Python string formatting.
(We prefer f-strings in this subject.)
Want to read more about it?
https://docs.python.org/3/library/string.html#formatstrings
"""

from math import ceil

name = "Gibson L-5 CES"
year = 1922
cost = 16035.9

print(f"{year} {name} for about ${ceil(cost)}!")

numbers = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
for i, number in enumerate(numbers, 1):
    print(f"2 ^ {i - 1} is {number}".strip())
