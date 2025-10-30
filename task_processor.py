from queue import Queue # Импортируем наш класс Queue

def process_tasks(task_queue):
    """
    Симулирует обработку задач из очереди.

    :param task_queue: Очередь задач, где каждая задача - кортеж (название, время выполнения).
    """
    current_time = 0
    while not task_queue.is_empty():
        task_name, duration = task_queue.dequeue()
        current_time += duration
        print(f"Задача '{task_name}' завершена в момент времени {current_time}.")

# Пример использования
if __name__ == "__main__":
    q = Queue()
    # Добавляем задачи: (название, время выполнения)
    tasks = [
        ("Задача 1", 5),
        ("Задача 2", 3),
        ("Задача 3", 8),
        ("Задача 4", 2)
    ]

    for task in tasks:
        q.enqueue(task)

    print("Начинаем обработку задач...")
    process_tasks(q)