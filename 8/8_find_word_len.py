# 26350
from itertools import product

TARGET_NUMBER = 31314


def three_vowel_neighbours(word: tuple) -> bool:
    if sum(c in vowel for c in word) != 3:
        return False

    for i in range(len(word) - 2):
        if word[i] in vowel and word[i + 1] in vowel and word[i + 2] in vowel:
            return True

    return False


def find_len_word(target_index: int, length) -> int | None:
    for index, comb in enumerate(product(letters, repeat=length), start=1):
        if index > target_index:
            return None

        if index % 2 != 0:
            continue

        if comb[0] != "Т" and comb[0] != "Р" and comb[0] != "К":
            continue

        if not three_vowel_neighbours(comb):
            continue

        if index == target_index:
            return length


letters = sorted(set("ТРАКТИР"))
vowel = ["А", "И"]
current_len = len(letters)
while True:
    if find_len_word(TARGET_NUMBER, current_len):
        print(current_len)
        break

    current_len += 1
