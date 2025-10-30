class Queue:
    def __init__(self):
        """
        Инициализирует пустую очередь.
        """
        self.items = []

    def enqueue(self, item):
        """
        Добавляет элемент в конец очереди.

        :param item: Элемент, который нужно добавить.
        """
        self.items.append(item)

    def dequeue(self):
        """
        Удаляет и возвращает первый элемент из очереди.

        :return: Первый элемент очереди.
        :raises IndexError: Если очередь пуста.
        """
        if self.is_empty():
            raise IndexError("Очередь пуста.")
        return self.items.pop(0)

    def peek(self):
        """
        Возвращает первый элемент очереди без его удаления.

        :return: Первый элемент очереди.
        :raises IndexError: Если очередь пуста.
        """
        if self.is_empty():
            raise IndexError("Очередь пуста.")
        return self.items[0]

    def is_empty(self):
        """
        Проверяет, пуста ли очередь.

        :return: True, если очередь пуста, иначе False.
        """
        return len(self.items) == 0