# 26350
from itertools import product

TARGET_NUMBER = 31314
LETTERS = sorted(set("ТРАКТИР"))


def three_vowel_neighbours(word: tuple[str, ...]) -> bool:
    vowels = ("А", "И")
    if sum(c in vowels for c in word) != 3:
        return False

    for i in range(len(word) - 2):
        if word[i] in vowels and word[i + 1] in vowels and word[i + 2] in vowels:
            return True

    return False


def find_len_word(target_index: int, length) -> int | None:
    for index, comb in enumerate(product(LETTERS, repeat=length), start=1):
        if index < target_index:
            continue

        if index % 2 != 0:
            return None

        if comb[0] != "Т" and comb[0] != "Р" and comb[0] != "К":
            return None

        if not three_vowel_neighbours(comb):
            return None

        return length


current_len = len(LETTERS)
while True:
    if find_len_word(TARGET_NUMBER, current_len):
        print(current_len)
        break

    current_len += 1
