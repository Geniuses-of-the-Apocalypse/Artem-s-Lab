ORDERS = [
    {"id": 1, "total": 7473,  "status": "paid"},
    {"id": 2, "total": 946,  "status": "processing"},
    {"id": 3, "total": 8532, "status": "new"},
]

#1
def total():
    def run(orders):
        return tuple(map(lambda x: x["total"], orders))
    return run

#2
class OptionalBox:
    def __init__(self, v): self.v = v
    def map(self, f): return OptionalBox(f(self.v)) if self.v is not None else OptionalBox(None)
    def val(self): return self.v

#3
def find_order(orders_iter, order_id):
    def matches(order):
        return order["id"] == order_id
    def search():
        return next(filter(matches, orders_iter), None)
    return OptionalBox(search())

#выводы
print(total()(ORDERS))
print(find_order(ORDERS, 2).map(lambda x: x["total"]).val())
print(find_order(ORDERS, 999).map(lambda x: x["total"]).val())
