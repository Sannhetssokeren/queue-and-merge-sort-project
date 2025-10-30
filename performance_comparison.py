import random
import time
from merge_sort import merge_sort
from bubble_sort import bubble_sort
import matplotlib.pyplot as plt

def measure_time_average(sort_func, arr, runs=3):
    """
    Измеряет среднее время выполнения функции сортировки.

    :param sort_func: Функция сортировки.
    :param arr: Входной список.
    :param runs: Количество прогонов для усреднения.
    :return: Среднее время выполнения.
    """
    total_time = 0
    for _ in range(runs):
        arr_copy = arr.copy()  # Копируем массив, чтобы не изменять исходный
        start_time = time.perf_counter()
        sort_func(arr_copy)
        end_time = time.perf_counter()
        total_time += (end_time - start_time)
    return total_time / runs

# Фиксируем зерно для воспроизводимости
random.seed(777)

# Измерение времени для разных размеров списков
sizes = [10, 100, 1000, 2000] # Уменьшил 5000, т.к. bubble_sort может быть очень медленным
merge_sort_times = []
bubble_sort_times = []

for size in sizes:
    arr = [random.randint(1, 10000) for _ in range(size)]

    # Время выполнения сортировки слиянием
    merge_sort_time = measure_time_average(merge_sort, arr)
    merge_sort_times.append(merge_sort_time)
    print(f"MergeSort, размер {size}: {merge_sort_time:.6f} сек")

    # Время выполнения сортировки пузырьком (только для небольших списков)
    if size <= 1000: # Ограничиваем размер для bubble_sort
        bubble_sort_time = measure_time_average(bubble_sort, arr)
        bubble_sort_times.append(bubble_sort_time)
        print(f"BubbleSort, размер {size}: {bubble_sort_time:.6f} сек")
    else:
        print(f"BubbleSort, размер {size}: Пропущено (слишком медленно)")
        bubble_sort_times.append(None) # Добавляем None для соответствия размерности

# Построение графика
plt.figure(figsize=(10, 6))
plt.plot(sizes, merge_sort_times, label="Сортировка слиянием", marker='o', color='blue')

# Для BubbleSort отображаем только те точки, где она была измерена
valid_sizes_bubble = [sizes[i] for i in range(len(sizes)) if bubble_sort_times[i] is not None]
valid_times_bubble = [time for time in bubble_sort_times if time is not None]
plt.plot(valid_sizes_bubble, valid_times_bubble, label="Сортировка пузырьком", marker='x', color='red')

plt.xlabel("Размер списка")
plt.ylabel("Среднее время выполнения (секунды)")
plt.title("Сравнение времени выполнения сортировок")
plt.legend()
plt.grid(True)
plt.savefig("sorting_performance_graph.png")  # Сохранение графика в файл
plt.show()

print("График сохранен как sorting_performance_graph.png")