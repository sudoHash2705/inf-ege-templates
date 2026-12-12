# 9778
from collections import Counter

with open("9_9778.csv") as file:
    for index, line in enumerate(file, start=1):
        numbers = list(map(int, line.split(";")))

        counter = Counter(numbers)
        unique_numbers = [num for num, count in counter.items() if count == 1]
        repeated_numbers = [num for num, count in counter.items() if count > 1]

        if len(unique_numbers) != 4:
            continue

        if repeated_numbers[0] >= (sum(unique_numbers) / len(unique_numbers)):
            print(index)
            break
