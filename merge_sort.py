def merge_sort(arr):
    """
    Сортирует список методом сортировки слиянием (MergeSort).

    :param arr: Список для сортировки.
    :return: Новый отсортированный список.
    """
    if len(arr) <= 1:  # Базовый случай: пустой список или один элемент
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])   # Рекурсивно сортируем левую половину
    right = merge_sort(arr[mid:])  # Рекурсивно сортируем правую половину

    # Сливаем отсортированные половины
    return merge(left, right)

def merge(left, right):
    """
    Сливает два отсортированных списка в один отсортированный список.

    :param left: Отсортированный список.
    :param right: Отсортированный список.
    :return: Новый отсортированный список, содержащий элементы из left и right.
    """
    merged = []
    i = j = 0

    # Сравниваем элементы из обоих списков и добавляем меньший в результат
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Добавляем оставшиеся элементы из left (если есть)
    while i < len(left):
        merged.append(left[i])
        i += 1

    # Добавляем оставшиеся элементы из right (если есть)
    while j < len(right):
        merged.append(right[j])
        j += 1

    return merged

# Пример использования
if __name__ == "__main__":
    arr = [38, 27, 43, 3, 9, 82, 10]
    print(f"Исходный список: {arr}")
    sorted_arr = merge_sort(arr)
    print(f"Отсортированный список: {sorted_arr}")