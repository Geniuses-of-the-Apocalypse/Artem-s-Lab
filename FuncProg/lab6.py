ORDERS = [
    {"id": 1, "total": 7473, "status": "paid"},
    {"id": 2, "total": 946, "status": "processing"},
    {"id": 3, "total": 8532, "status": "new"},
]

def get_total(order):
    return order["total"]

#1
def total():
    def run(orders):
          return tuple(map(get_total, orders))
    return run

#2
class OptionalBox:
    def __init__(self, f):
        self.f = f
    def map(self, f):
        def apply(v):
            return f(v) if v is not None else None
        return OptionalBox(lambda: apply(self.val()))
    def val(self):
        return self.f()

#3
def find_order(orders_iter):
    def run(order_id):
        def matches(order):
            return order["id"] == order_id
        def search():
            return next(filter(matches, orders_iter), None)
        return OptionalBox(search)
    return run

TOTAL = total()
ORDER_2 = find_order(ORDERS)(2).map(get_total)
ORDER_999 = find_order(ORDERS)(999).map(get_total)
    
print(TOTAL(ORDERS))
print(ORDER_2.val())
print(ORDER_999.val())
