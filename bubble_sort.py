def bubble_sort(arr):
    """
    Сортирует список методом пузырька (Bubble Sort).

    :param arr: Список для сортировки.
    :return: Новый отсортированный список.
    """
    # Создаем копию списка, чтобы не изменять оригинальный
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

# Пример использования (необязательно для сравнения)
if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    print(f"Исходный список (Bubble): {arr}")
    sorted_arr = bubble_sort(arr)
    print(f"Отсортированный список (Bubble): {sorted_arr}")