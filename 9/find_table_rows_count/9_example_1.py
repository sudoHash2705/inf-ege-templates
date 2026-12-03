# 31506
with open("9_31506.csv") as file:
    count = 0
    for line in file:
        numbers = list(map(int, line.split(";")))
        numbers_set = set(numbers)

        if len(numbers_set) != len(numbers):
            continue

        numbers.sort()
        if 2 * (numbers[0] + numbers[-1]) > sum(numbers[1:-1]):
            count += 1

    print(count)
