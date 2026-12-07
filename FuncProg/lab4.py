#3f6fcad9070e7cc0aa4ccfb36b7524380691bc21eba8a55f72f8e4296c8657f0
from functools import partial

PRODUCTS = (
    {"name": "apple",  "category": "fruit"},
    {"name": "potato", "category": "vegetable"},
    {"name": "orange", "category": "fruit"},)

NUMBERS = (11, 4, 7, 3, 19)

#1
filter_by = lambda key: lambda value: lambda items: tuple(item for item in items if item.get(key) == value)

print("filter_by вывод fruit:\n", filter_by("category")("fruit")(PRODUCTS))

# 2
filter_by_category = partial((filter_by)("category"))

print("filter_by_category вывод vegetable:\n", filter_by_category("vegetable")(PRODUCTS))

#3 
greater_than = lambda threshold: lambda x: x > threshold

print("greater_than вывод >5:\n" ,list(filter(greater_than(5), NUMBERS)))
