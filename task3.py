def create_rating(students: list) -> list:
    n = len(students)
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            if students[j][1] > students[max_idx][1]:
                max_idx = j
        students[i], students[max_idx] = students[max_idx], students[i]  
    return students
students_list = [
    ("Олена", 4.2),
    ("Максим", 4.8),
    ("Дмитро", 3.9),
    ("Марія", 5.0),
    ("Андрій", 4.5)
]
print(" Початковий список студентів ")
for name, score in students_list:
    print(f"Студент: {name}, Середній бал: {score}")
rating = create_rating(students_list)
print("\n Підсумковий рейтинг (Selection Sort за спаданням) ")
for index, (name, score) in enumerate(rating, start=1):
    print(f"{index} місце: {name} — {score} балів")
