class PhoneBook:
    def __init__(self, initial_capacity=8):
        self.capacity = initial_capacity
        self.size = 0               
        self.table = [[] for _ in range(self.capacity)]
    def _hash_function(self, key: str) -> int:
        """Власна хеш-функція (Поліноміальне хешування рядка)."""
        hash_value = 0
        p = 31
        for char in key:
            hash_value = (hash_value * p + ord(char))
        return hash_value % self.capacity
    def _resize(self):
        """Автоматичне збільшення таблиці вдвічі та рехешування даних."""
        old_table = self.table
        self.capacity *= 2
        self.size = 0
        self.table = [[] for _ in range(self.capacity)]
        for bucket in old_table:
            for key, value in bucket:
                self.add(key, value)
    @property
    def load_factor(self) -> float:
        """Обчислення поточного коефіцієнта заповнення."""
        return self.size / self.capacity
    def add(self, name: str, phone: str):
        """Додавання або оновлення контакту."""
        if self.load_factor > 0.75:
            self._resize()
        index = self._hash_function(name)
        bucket = self.table[index]
        for i, (k, v) in enumerate(bucket):
            if k == name:
                bucket[i] = (name, phone)
                return
        bucket.append((name, phone))
        self.size += 1
    def get(self, name: str) -> str:
        """Отримання номера телефону за іменем."""
        index = self._hash_function(name)
        bucket = self.table[index]
        for k, v in bucket:
            if k == name:
                return v
        return "Контакт не знайдено"
    def delete(self, name: str) -> bool:
        """Видалення контакту із таблиці."""
        index = self._hash_function(name)
        bucket = self.table[index]
        for i, (k, v) in enumerate(bucket):
            if k == name:
                bucket.pop(i)
                self.size -= 1
                return True
        return False
    def contains(self, name: str) -> bool:
        """Перевірка наявності контакту (повертає True/False)."""
        index = self._hash_function(name)
        bucket = self.table[index]
        for k, _ in bucket:
            if k == name:
                return True
        return False
    def __len__(self) -> int:
        """Визначення кількості контактів."""
        return self.size
book = PhoneBook(initial_capacity=4)
print(" Тестування структури PhoneBook ")
book.add("Андрій", "+380971111111")
book.add("Марія", "+380502222222")
book.add("Олена", "+380633333333")
print(f"Додано 3 контакти. Поточний розмір масиву: {book.capacity}, Заповнення: {book.load_factor:.2f}")
book.add("Дмитро", "+380934444444")
print(f"Додано 4-й контакт. Новий розмір масиву (після рехешування): {book.capacity}")
print(f"Пошук номера для 'Марія': {book.get('Марія')}")
print(f"Чи є 'Олексій' у довіднику?: {book.contains('Олексій')}")
print(f"Загальна кількість контактів: {len(book)}")
print(f"Видаляємо 'Андрій'")
book.delete("Андрій")
print(f"Пошук 'Андрій' після видалення: {book.get('Андрій')}")
print(f"Загальна кількість контактів тепер: {len(book)}")