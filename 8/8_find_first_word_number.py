# 31505
from itertools import product

LETTERS = sorted(set("АКЦЕНТ"))


for index, comb in enumerate(product(LETTERS, repeat=5), start=1):
    if index % 2 != 0:
        continue

    if comb[0] in ("А", "Е", "К"):
        continue

    if comb.count("Т") < 1:
        continue

    print(index)
    break
