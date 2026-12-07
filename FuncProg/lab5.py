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
filtered = tuple(filter(lambda s: s["grade"] > 4.0, STUDENTS))
print(filtered)

#3
total_age = reduce(lambda acc, s: acc + s["age"], filtered, 0)
average_age = total_age / len(filtered)
print("Средний возраст:", average_age)
