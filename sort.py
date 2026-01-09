import logging
import random
import time
import math

logging.basicConfig(
    level=logging.INFO,
    format='%(message)s',
    handlers=[
        logging.FileHandler('sorting_algorithms.log', mode='w', encoding='utf-8'),
        logging.StreamHandler()
    ]
)


class SortingAnalyzer:
    def __init__(self):
        self.results = {}

    def generate_test_cases(self) -> dict[str, list[int]]:
        """Генерация различных тестовых наборов данных"""
        return {
            "Случайный массив (10)": random.sample(range(1, 100), 10),
            "Случайный массив (50)": random.sample(range(1, 1000), 50),
            "Уже отсортированный": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
            "Обратно отсортированный": [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
            "Все одинаковые": [5, 5, 5, 5, 5, 5, 5, 5, 5, 5],
            "Частично отсортированный": [1, 2, 3, 7, 5, 6, 4, 8, 9, 10],
            "С повторяющимися": [3, 1, 4, 1, 5, 9, 2, 6, 5, 3],
        }


def bubble_sort(mas: list[int]) -> tuple[list[int], int]:
    """
    Пузырьковая сортировка - O(n²)
    :param mas: Список интов
    :return: Отсортированный список интов и кол-во итераций
    """
    logging.info(f"=== Пузырьковая сортировка ===")
    logging.info(f"Входной массив: {mas}")
    n = len(mas)
    count = 0
    comparisons = 0
    for i in range(n - 1):
        logging.info(f"--- Внешний цикл {i + 1} ---")
        for j in range(n - 1 - i):
            logging.info(f"Сравниваем {mas[j]} с {mas[j + 1]}")
            if mas[j] > mas[j + 1]:
                mas[j], mas[j + 1] = mas[j + 1], mas[j]
                count += 1
                logging.info(f"Перестановка: {mas}")
    logging.info(f"Результат: {mas}, перестановок: {count}\n")
    return mas, count, comparisons

mas = list(map(int, input().split()))
sorted_mas, count, comparisons = bubble_sort(mas)
print(*sorted_mas, f"[кол-во итераций: {count}]")

def selection_sort(nums: list[int]) -> tuple[list[int], int]:
    """
    Сортировка выборкой - O(n²)
    :param nums: список интов
    :return: отсортированный список и количество итераций
    """
    logging.info(f"=== Сортировка выборкой ===")
    logging.info(f"Входной массив: {nums}")
    k = 0
    comparisons = 0
    for i in range(len(nums)):
        index = i
        logging.info(f"--- Итерация {i + 1} ---")
        logging.info(f"Текущий минимум: nums[{index}] = {nums[index]}")
        for j in range(i + 1, len(nums)):
            if nums[index] > nums[j]:
                index = j
                logging.info(f"Новый минимум: nums[{index}] = {nums[index]}")
        nums[i], nums[index] = nums[index], nums[i]
        k += 1
    return nums, k, comparisons

nums = list(map(int, input().split()))
sorted_nums, k, comparisons = selection_sort(nums)
print(*sorted_nums, f"[кол-во итераций: {k}]")


def insertion_sort(nums: list[int]) -> tuple[list[int], int]:
    """
    Сортировка вставками - O(n²) в худшем, O(n) в лучшем
    :param nums:
    :return:
    """
    logging.info(f"=== Сортировка вставками ===")
    logging.info(f"Входной массив: {nums}")
    k = 0
    comparisons = 0
    shifts = 0
    for i in range(1, len(nums)):
        elem = nums[i]
        logging.info(f"--- Обрабатываем элемент {elem} на позиции {i} ---")
        j = i - 1
        while j >= 0 and nums[j] > elem:
            nums[j + 1] = nums[j]
            logging.info(f"Сдвигаем {nums[j]} вправо: {nums}")
            j -= 1
        nums[j + 1] = elem
        k += 1
        logging.info(f"Вставляем {elem} на позицию {j + 1}: {nums}")
    logging.info(f"Результат: {nums}, итераций: {k}")
    return nums, k, comparisons, shifts

nums = list(map(int, input().split()))
sorted_nums, k, comparisons, shifts = insertion_sort(nums)
print(*sorted_nums, f"[кол-во итераций: {k}]")

def heapify(nums, heap_size, root_index):
    largest = root_index
    l_child = (2 * root_index) + 1
    r_child = (2 * root_index) + 2
    if l_child < heap_size and nums[l_child] > nums[largest]:
        largest = l_child
    if r_child < heap_size and nums[r_child] > nums[largest]:
        largest = r_child
    if largest != root_index:
        nums[root_index], nums[largest] = nums[largest], nums[root_index]
        logging.info(f"Перестановка в куче: {nums}")
        heapify(nums, heap_size, largest)


def heap_sort(nums: list[int]) -> tuple[list[int], int]:
    """
    Пирамидальная сортировка - O(n log n)
    :param nums: список интов
    :return: отсортированный список и количество итераций
    """
    logging.info(f"=== Пирамидальная сортировка ===")
    logging.info(f"Входной массив: {nums}")
    n = len(nums)
    k = 0
    comparisons = 0
    swaps = 0
    logging.info("Построение кучи:")
    for i in range(n, -1, -1):
        heapify(nums, n, i)
        k += 1
    logging.info(f"Куча построена: {nums}")

    logging.info("Извлечение элементов из кучи:")
    for i in range(n - 1, 0, -1):
        nums[i], nums[0] = nums[0], nums[i]
        heapify(nums, i, 0)
        k += 1
    logging.info(f"Результат: {nums}, итераций: {k}")
    return nums, k, comparisons, swaps


nums = list(map(int, input().split()))
sorted_nums, k, comparisons, swaps = heap_sort(nums)
print(*sorted_nums, f"[кол-во итераций: {k}]")


def merge_two_list(a, b):
    """
    Сортировка слиянием - O(n log n)
    :param a: первый отсортированный список
    :param b: второй отсортированный список
    :return: слияние двух отсортированных списков
    """
    c = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            c.append(a[i])
            i += 1
        else:
            c.append(b[j])
            j += 1
    if i < len(a):
        c += a[i:]
    if j < len(b):
        c += b[j:]
    return c


def merge_sort(s: list[int]) -> tuple[list[int], int]:
    """

    :param s: список интов
    :return: список отсортированный и количество итераций
    """
    if len(s) == 1:
        return s, 0

    middle = len(s) // 2
    left, l_count = merge_sort(s[:middle])
    right, r_count = merge_sort(s[middle:])

    result = merge_two_list(left, right)
    iterations = 1 + l_count + r_count

    logging.info(f"Слияние: {left} + {right} = {result}")
    return result, iterations

s = list(map(int, input().split()))
sorted_s, k = merge_sort(s)
print(*sorted_s, f"[кол-во итераций: {k}]")


def quick_sort(s):
    """
    Быстрая сортировка - O(n log n) в среднем, O(n²) в худшем
    :param s: список интов
    :return: отсортированный список
    """
    if len(s) <= 1:
        return s, 0

    elem = s[0]
    left = list(filter(lambda x: x < elem, s))
    middle = [i for i in s if i == elem]
    right = list(filter(lambda x: x > elem, s))

    logging.info(f"Опорный элемент: {elem}")
    logging.info(f"Левая часть: {left}, средняя: {middle}, правая: {right}")

    left_sorted, left_count = quick_sort(left)
    right_sorted, right_count = quick_sort(right)

    iterations = 1 + left_count + right_count
    result = left_sorted + middle + right_sorted

    logging.info(f"Объединение: {left_sorted} + {middle} + {right_sorted} = {result}")
    return result, iterations

s = list(map(int, input().split()))
sorted_s, k = quick_sort(s)
print(*sorted_s, f"[кол-во итераций: {k}]")


if __name__ == "__main__":
    analyzer = SortingAnalyzer()
    test_cases = analyzer.generate_test_cases()

    for case_name, test_data in test_cases.items():
        logging.info(f"\n{case_name}: {test_data}")
        start_time = time.time()
        result, swaps, comparisons = bubble_sort(test_data.copy())
        end_time = time.time()

        logging.info(f"Результат: {result}")
        logging.info(f"Перестановок: {swaps}, Сравнений: {comparisons}")
        logging.info(f"Время выполнения: {end_time - start_time:.6f} сек")
        logging.info(f"O(n²) = {len(test_data) ** 2}, Фактические операции: {swaps + comparisons}")

    for case_name, test_data in test_cases.items():
        logging.info(f"\n{case_name}: {test_data}")
        start_time = time.time()
        result, swaps, comparisons = selection_sort(test_data.copy())
        end_time = time.time()

        logging.info(f"Результат: {result}")
        logging.info(f"Перестановок: {swaps}, Сравнений: {comparisons}")
        logging.info(f"Время выполнения: {end_time - start_time:.6f} сек")
        logging.info(f"O(n²) = {len(test_data) ** 2}, Фактические операции: {swaps + comparisons}")

    for case_name, test_data in test_cases.items():
        logging.info(f"\n{case_name}: {test_data}")
        start_time = time.time()
        result, iterations, comparisons, shifts = insertion_sort(test_data.copy())
        end_time = time.time()

        logging.info(f"Результат: {result}")
        logging.info(f"Итераций: {iterations}, Сравнений: {comparisons}, Сдвигов: {shifts}")
        logging.info(f"Время выполнения: {end_time - start_time:.6f} сек")
        logging.info(f"Всего операций: {comparisons + shifts}")

    for case_name, test_data in test_cases.items():
        logging.info(f"\n{case_name}: {test_data}")
        start_time = time.time()
        result, iterations, comparisons, swaps = heap_sort(test_data.copy())
        end_time = time.time()

        logging.info(f"Результат: {result}")
        logging.info(f"Итераций: {iterations}, Сравнений: {comparisons}, Перестановок: {swaps}")
        logging.info(f"Время выполнения: {end_time - start_time:.6f} сек")
        logging.info(f"O(n log n) = {len(test_data) * math.log2(len(test_data)) if len(test_data) > 0 else 0:.2f}")

    for case_name, test_data in test_cases.items():
        logging.info(f"\n{case_name}: {test_data}")
        start_time = time.time()
        result, merges = merge_sort(test_data.copy())
        end_time = time.time()

        logging.info(f"Результат: {result}")
        logging.info(f"Слияний: {merges}")
        logging.info(f"Время выполнения: {end_time - start_time:.6f} сек")
        logging.info(f"O(n log n) = {len(test_data) * math.log2(len(test_data)) if len(test_data) > 0 else 0:.2f}")

    for case_name, test_data in test_cases.items():
        logging.info(f"\n{case_name}: {test_data}")
        start_time = time.time()
        result = quick_sort(test_data.copy())
        end_time = time.time()

        logging.info(f"Результат: {result}")
        logging.info(f"Время выполнения: {end_time - start_time:.6f} сек")

    large_test = random.sample(range(1, 1000), 100)
    logging.info(f"\nТЕСТ НА БОЛЬШОМ МАССИВЕ (100 элементов): {large_test[:10]}...")

    algorithms = {
        "Пузырьковая": bubble_sort,
        "Выбором": selection_sort,
        "Вставками": insertion_sort,
        "Пирамидальная": heap_sort,
        "Слиянием": merge_sort,
        "Быстрая": quick_sort
    }

    results = {}

    for name, algorithm in algorithms.items():
        test_data = large_test.copy()
        start_time = time.time()

        if name == "Быстрая":
            result, comparisons, swaps = algorithm(test_data)
            results[name] = {
                'time': time.time() - start_time,
                'comparisons': comparisons,
                'swaps': swaps,
                'total_ops': comparisons + swaps
            }
        elif name == "Слиянием":
            result, merges, comparisons = algorithm(test_data)
            results[name] = {
                'time': time.time() - start_time,
                'comparisons': comparisons,
                'merges': merges,
                'total_ops': comparisons + merges
            }
        elif name == "Вставками":
            result, iterations, comparisons, shifts = algorithm(test_data)
            results[name] = {
                'time': time.time() - start_time,
                'comparisons': comparisons,
            }