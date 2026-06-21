def merge_orders(web_orders: list, app_orders: list) -> list:
    merged_list = []
    i = 0
    j = 0
    while i < len(web_orders) and j < len(app_orders):
        if web_orders[i][1] <= app_orders[j][1]:
            merged_list.append(web_orders[i])
            i += 1 
        else:
            merged_list.append(app_orders[j])
            j += 1
    while i < len(web_orders):
        merged_list.append(web_orders[i])
        i += 1
    while j < len(app_orders):
        merged_list.append(app_orders[j])
        j += 1
    return merged_list
web_source = [
    ("Замовлення_Веб_1", "2026-05-22 09:00:00"),
    ("Замовлення_Веб_3", "2026-05-22 10:15:00"),
    ("Замовлення_Веб_4", "2026-05-22 11:30:00")
]
app_source = [
    ("Замовлення_Дод_2", "2026-05-22 09:45:00"),
    ("Замовлення_Дод_5", "2026-05-22 12:00:00")
]
print(" Вхідні списки замовлень ")
print("Джерело Сайт:", web_source)
print("Джерело Додаток:", app_source)
final_timeline = merge_orders(web_source, app_source)
print(" Об'єднана хронологічна стрічка замовлень ")
for order_id, timestamp in final_timeline:
    print(f"[{timestamp}] -> {order_id}")
