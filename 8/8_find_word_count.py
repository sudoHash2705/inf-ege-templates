# 31216
from itertools import product

LETTERS = sorted(set("ЦВЕТОК"))

count = 0
for index, comb in enumerate(product(LETTERS, repeat=6), start=1):
    if index % 2 == 0:
        continue

    if comb.count("Т") != 2 or comb.count("Ц") != 1:
        continue

    if set(comb) & {"В", "Е", "К"}:
        continue

    count += 1

print(count)
