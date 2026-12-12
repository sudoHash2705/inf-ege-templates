# 27621
with open("9_27621.csv") as file:
    for index, line in enumerate(file, start=1):
        numbers = list(map(int, line.split(";")))
        numbers_set = set(numbers)

        if len(numbers) != len(numbers_set):
            continue

        numbers.sort()

        if numbers[-1] - numbers[0] == sum(numbers[1:-1]):
            print(index)
            break
