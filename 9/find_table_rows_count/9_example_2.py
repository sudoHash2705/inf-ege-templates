# 24889
from collections import Counter


def has_repeated_max_only(nums: list[int], max_num: int) -> bool:
    counter = Counter(nums)
    if not (3 <= counter[max_num] <= 4):
        return False

    for num, num_count in counter.items():
        if num != max_num and num_count > 1:
            return False

    return True


def find_unique_nums(nums: list[int]) -> list:
    counter = Counter(nums)

    result = []
    for num, num_count in counter.items():
        if num_count == 1:
            result.append(num)
    return result


with open("9_24889.csv") as file:
    count = 0
    for line in file:
        numbers = list(map(int, line.split(";")))
        max_element = max(numbers)

        if not has_repeated_max_only(numbers, max_element):
            continue

        unique_numbers = sorted(find_unique_nums(numbers))
        if (unique_numbers[0] + unique_numbers[-1]) <= sum(unique_numbers[1:-1]):
            count += 1

    print(count)
