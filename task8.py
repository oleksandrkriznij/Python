class Deque:
    def __init__(self):
        self.items = []
    def is_empty(self) -> bool:
        """Перевірка черги на порожнечу."""
        return len(self.items) == 0
    def add_front(self, item):
        """Додавання елемента в початок черги."""
        self.items.insert(0, item)
    def add_rear(self, item):
        """Додавання елемента в кінець черги."""
        self.items.append(item)
    def remove_front(self):
        """Видалення та повернення елемента з початку черги."""
        if self.is_empty():
            return None
        return self.items.pop(0)
    def remove_rear(self):
        """Видалення та повернення елемента з кінця черги."""
        if self.is_empty():
            return None
        return self.items.pop()
    def size(self) -> int:
        """Повертає поточну кількість елементів."""
        return len(self.items)
def is_palindrome(phrase: str) -> bool:
    cleaned_phrase = "".join(char.lower() for char in phrase if char.isalnum())
    if not cleaned_phrase:
        return True
    deque = Deque()
    for char in cleaned_phrase:
        deque.add_rear(char)
    while deque.size() > 1:
        front_char = deque.remove_front()
        rear_char = deque.remove_rear()
        if front_char != rear_char:
            return False
    return True
print(" Перевірка фраз на паліндром через Deque ")
phrase_1 = "А роза упала на лапу Азора"
print(f"Фраза 1: \"{phrase_1}\"")
print(f"Результат: {is_palindrome(phrase_1)}")
phrase_2 = "Кіт утік, бо кіт утік."
print(f"Фраза 2: \"{phrase_2}\"")
print(f"Результат: {is_palindrome(phrase_2)}") 
phrase_3 = "Привіт, як твої справи на практиці?"
print(f"Фраза 3: \"{phrase_3}\"")
print(f"Результат: {is_palindrome(phrase_3)}")