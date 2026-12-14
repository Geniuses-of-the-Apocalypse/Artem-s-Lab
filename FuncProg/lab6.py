#474adb38ae03dcc83c0e433754b82ea69455b942b0e9afcc9845c52cc95b27c0

ORDERS = [
    {"id": 1, "total": 7473, "status": "paid"},
    {"id": 2, "total": 946, "status": "processing"},
    {"id": 3, "total": 8532, "status": "new"},
]

def get_total(order):
    return order["total"]

#1
def total(orders):
    return map(get_total, orders)

#2
class OptionalBox:
    def __init__(self, f):
        self.f = f
    def map(self, f):
        return OptionalBox(lambda: (lambda v: f(v) if v is not None else None)(self()))
    def __call__(self):
        return self.f()

#3
def find_order(orders_iter):
    return lambda order_id: OptionalBox(
        lambda: next(filter(lambda order: order["id"] == order_id, orders_iter), None)
    )

TOTAL = total(ORDERS)
ORDER_2 = find_order(ORDERS)(2).map(get_total)
ORDER_999 = find_order(ORDERS)(999).map(get_total)

print(tuple(TOTAL)) #(7473, 946, 8532)
print(ORDER_2()) #946
print(ORDER_999()) #None
