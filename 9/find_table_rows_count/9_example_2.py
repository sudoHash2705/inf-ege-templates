# Источник: kompege.ru
# id задачи: 24889

# В этом примере рассматривается прототип 9 номера,
# в котором нужно найти кол-во строк, выполняющие какие-то условия

# Для этого номера нам понадобится Counter.
# Counter создаёт dict из элементов массива и количества их повторений,
# например, Counter([1, 1, 2, 2, 2, 3, 3, 3, 4]) -> Counter({2: 3, 3: 3, 1: 2, 4: 1})
from collections import Counter


# По условию задачи максимальный элемент должен повторяться 3 или 4 раза,
# остальные числа должны быть различные
def has_repeated_max_only(nums: list[int]) -> bool:
    max_num = max(nums)
    counter = Counter(nums)
    if not (3 <= counter[max_num] <= 4):
        return False
    # Тут мы dict разбивает на items(число, кол-во в массиве), к примеру
    # {2: 3, 3: 3, 1: 2, 4: 1} -> dict_items([(2, 3), (3, 3), (1, 2), (4, 1)])
    for num, num_count in counter.items():
        # Если какое-то число повторилось и оно НЕ равняется максимальному
        # элементу, то это противоречит условию, возвращаем False
        if num != max_num and num_count > 1:
            return False
    # Если всё нормально, возвращаем True
    return True


# Также по условию задачи нам понадобятся неповторяющиеся элементы массива
# Тут всё просто: если у числа num_count = 1, значит это число встречается 1 раз
def find_unique_nums(nums: list[int]) -> list:
    counter = Counter(nums)
    result = []
    for num, num_count in counter.items():
        if num_count == 1:
            result.append(num)
    return result


# Открываем файл с конструкцией with open("имя_файла.csv") as file
with open("9_24889.csv") as file:
    count = 0
    for line in file:
        # Разберём на конкретном примере, что делает эта строчка кода.
        # Допустим, у вас есть строка 1;10;7;6
        # Сначала питон разделит строку на раздельные символы по
        # символу ";", это как раз делает split(";")
        # то есть line.split(";") -> ['1', '10', '7', '6']
        # далее map(int, line.split(";")), он переводит каждый
        # элемент массива из str в int, НО на выходе получится объект
        # map, чтобы его перевести в массив, нужно вызвать list
        # и тогда уже получится [1, 10, 7, 6]
        numbers = list(map(int, line.split(";")))
        # Если повторяется не только максимальный элемент,
        # то такие числа не подходят
        if not has_repeated_max_only(numbers):
            continue

        # Находим 'уникальные' числа и сортируем их по возрастанию
        unique_numbers = sorted(find_unique_nums(numbers))

        # Сумма минимального и максимального из неповторяющихся чисел не
        # больше суммы других неповторяющихся
        if (unique_numbers[0] + unique_numbers[-1]) <= sum(unique_numbers[1:-1]):
            count += 1

    # Ответ
    print(count)
