class Stack:
    """Класс, реализующий структуру данных Стек (LIFO)."""

    def __init__(self):
        self.items = []

    def is_empty(self) -> bool:
        """Проверка стека на пустоту. Возвращает True или False."""
        return len(self.items) == 0

    def push(self, item) -> None:
        """Добавляет новый элемент на вершину стека."""
        self.items.append(item)

    def pop(self):
        """Удаляет верхний элемент стека и возвращает его."""
        if not self.is_empty():
            return self.items.pop()
        return None

    def peek(self):
        """Возвращает верхний элемент стека, но не удаляет его."""
        if not self.is_empty():
            return self.items[-1]
        return None

    def size(self) -> int:
        """Возвращает количество элементов в стеке."""
        return len(self.items)


# Небольшой блок для самопроверки (не запустится при импорте в другие файлы)
if __name__ == '__main__':
    s = Stack()
    print(f"Стек пуст? {s.is_empty()}")
    s.push(1)
    s.push(2)
    print(f"Верхний элемент: {s.peek()}")
    print(f"Удалили: {s.pop()}")
    print(f"Размер: {s.size()}")
