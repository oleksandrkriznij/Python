def find_product(products: list, target: str) -> int:
    current_index = 0
    for product in products:
        if product == target:
            return current_index + 1
        current_index += 1
    return -1
store_products = ["Ноутбук", "Смартфон", "Навушники", "Монітор", "Мишка"]
print(" Пошукова система інтернет-магазину ")
print("Доступні товари:", store_products)
search_target_1 = "Навушники"
print("Шукаємо:", search_target_1)
position_1 = find_product(store_products, search_target_1)
if position_1 != -1:
    print("Результат: Товар знайдено на позиції", position_1)
else:
    print("Результат: Товар не знайдено")
search_target_2 = "Клавіатура"
print("Шукаємо:", search_target_2)
position_2 = find_product(store_products, search_target_2)
if position_2 != -1:
    print("Результат: Товар знайдено на позиції", position_2)
else:
    print("Результат: Товар не знайдено")
