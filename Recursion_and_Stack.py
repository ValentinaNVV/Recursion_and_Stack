# 01. Факториал числа n
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

# Пример использования:
print("Факториал 6:", factorial(6)) # Вывод: 720
print("Факториал 5:", factorial(5)) # Вывод: 120

# 02. Рекурсивная функция для вычисления суммы всех элементов в списке
def sum_list(lst):
    if len(lst) == 0:
        return 0
    else:
        return lst[0] + sum_list(lst[1:])

# Пример использования:
numbers = [1, 2, 3, 4, 5]
print("Сумма элементов списка [1, 2, 3, 4, 5]:", sum_list(numbers)) # Вывод: 15

# 03. Рекурсивная функция для выполения бинарного поиска в отсортированном списке
def binary_search(arr, target):
    if len(arr) == 0:
        return -1
    mid = len(arr) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        result = binary_search(arr[mid + 1:], target)
        return mid + 1 + result if result != -1 else -1
    else:
        return binary_search(arr[:mid], target)
    
# Пример использования:
sorted_list = [1, 3, 5, 7, 9, 11, 13, 15]
print("Ищем 7 в списке: индекс", binary_search(sorted_list, 7))

# 04. Класс стека (Stack) с методами push, pop, is_empty и peek
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        else:
            raise IndexError("Стек пуст")

    def is_empty(self):
        return len(self.items) == 0

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            raise IndexError("Стек пуст")
        
# Пример использования:
stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)
print("Верхний элемент стека:", stack.peek()) # Вывод: 3
print("Извлеченный элемент:", stack.pop()) # Вывод: 3
print("Стек пуст?", stack.is_empty()) # Вывод: False