# 27620
from itertools import product

LETTERS = sorted(set("ЦИТРУС"))


def has_double_letters(seq: tuple[str, ...], symbol: str) -> bool:
    for i in range(len(seq) - 1):
        if seq[i] == symbol and seq[i + 1] == symbol:
            return True

    return False


last_index = -1
for index, comb in enumerate(product(LETTERS, repeat=5), start=1):
    if comb.count("И") != 2:
        continue

    if has_double_letters(comb, "Ц"):
        continue

    last_index = index

print(last_index)
