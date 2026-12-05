# 31147
with open("9_31147.csv") as file:
    highest_number = -1
    for index, line in enumerate(file, start=1):
        numbers = list(map(int, line.split(";")))
        numbers_set = set(numbers)

        if len(numbers) != len(numbers_set):
            continue

        numbers.sort()
        if 2 * sum(numbers[:3]) < sum(numbers[3:]):
            highest_number = index

    print(highest_number)



