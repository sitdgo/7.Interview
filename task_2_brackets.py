# ИМПОРТИРУЕМ класс Stack из нашего первого файла
from task_1_stack import Stack


def is_balanced(expression: str) -> str:
    """Функция проверки сбалансированности скобок."""
    stack = Stack()
    brackets_mapping = {')': '(', ']': '[', '}': '{'}

    for char in expression:
        # Если скобка открывающая — кладем на вершину стека
        if char in '([{':
            stack.push(char)
        # Если скобка закрывающая
        elif char in ')]}':
            # Если стек пуст, значит для этой закрывающей нет пары
            if stack.is_empty():
                return "Несбалансированно"

            # Достаем последнюю добавленную открывающую скобку
            top = stack.pop()

            # Проверяем, совпадает ли она с нужным типом (например, для ')' нужна '(' )
            if brackets_mapping[char] != top:
                return "Несбалансированно"

    # Если мы дошли до конца строки и стек пуст — всё идеально
    if stack.is_empty():
        return "Сбалансированно"
    else:
        # Если в стеке остались открывающие скобки без пары
        return "Несбалансированно"


if __name__ == '__main__':
    print("--- Сбалансированные (должно быть 'Сбалансированно') ---")
    print(is_balanced("(((([{}]))))"))
    print(is_balanced("[([])((([[[]]])))]{()}"))
    print(is_balanced("{{[()]}}"))

    print("\n--- Несбалансированные (должно быть 'Несбалансированно') ---")
    print(is_balanced("}{}"))
    print(is_balanced("{{[(])]}}"))
    print(is_balanced("[[{())}]"))
