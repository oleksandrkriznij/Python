def search_dictionary(dictionary: list, word: str) -> str:
    left = 0
    right = len(dictionary) - 1
    while left <= right:
        mid = (left + right) // 2
        current_word = dictionary[mid][0]
        if current_word == word:
            return dictionary[mid][1]
        elif current_word < word:
            left = mid + 1
        else:
            right = mid - 1
    return "Слово не знайдено"
e_dictionary = [
    ("API", "Інтерфейс прикладного програмування"),
    ("Bug", "Помилка в коді програми"),
    ("Compiler", "Програма, що перетворює вихідний код у машинний"),
    ("Database", "Впорядкована сукупність даних"),
    ("Framework", "Платформа для швидкої розробки програмного забезпечення")
]
print(" Електронний IT-Словник (Бінарний пошук) ")
search_word_1 = "Compiler"
print(f"Шукаємо слово: '{search_word_1}'")
result_1 = search_dictionary(e_dictionary, search_word_1)
print(f"Значення: {result_1}")
search_word_2 = "Python"
print(f"Шукаємо слово: '{search_word_2}'")
result_2 = search_dictionary(e_dictionary, search_word_2)
print(f"Значення: {result_2}") 
