# 24346
from collections import Counter


def is_all_numbers_repeated(nums: list[int]) -> bool:
    counter = Counter(nums)
    for num_count in counter.values():
        if num_count == 1:
            return False

    return True


def find_repeated_numbers(nums: list[int]) -> list:
    counter = Counter(nums)
    result = []
    for num, num_count in counter.items():
        if num_count > 1:
            result.extend([num] * num_count)

    return result


def find_unique_numbers(nums: list[int]) -> list:
    counter = Counter(nums)
    result = []
    for num, num_count in counter.items():
        if num_count == 1:
            result.append(num)

    return result


with open("9_24346.csv") as file:
    highest_number = -1
    for index, line in enumerate(file, start=1):
        numbers = list(map(int, line.split(";")))

        if sum(numbers) % 2 == 0:
            continue

        if is_all_numbers_repeated(numbers):
            continue

        repeated_numbers = find_repeated_numbers(numbers)
        unique_numbers = find_unique_numbers(numbers)

        if sum(repeated_numbers) ** 2 > sum(unique_numbers) ** 2:
            highest_number = index

    print(highest_number)
