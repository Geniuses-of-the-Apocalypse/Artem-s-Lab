#3f6fcad9070e7cc0aa4ccfb36b7524380691bc21eba8a55f72f8e4296c8657f0
from functools import reduce

STUDENTS = [
    {"name": "Анна", "age": 20, "grade": 4.5},
    {"name": "Борис", "age": 22, "grade": 3.8},
    {"name": "Виктор", "age": 19, "grade": 4.2},
    {"name": "Галина", "age": 21, "grade": 4.9},
    {"name": "Дмитрий", "age": 23, "grade": 3.5},
]

#1
result = tuple(map(lambda s: f"Имя: {s['name']}, Оценка: {s['grade']}", STUDENTS))
print(result)

#2
filtered_grade = tuple(filter(lambda s: s["grade"] > 4.0, STUDENTS))
print(filtered_grade)

#3
average_age = reduce(lambda acc, s: acc + s["age"], filtered_grade, 0) / len(filtered_grade)
print("Средний возраст:", average_age)
