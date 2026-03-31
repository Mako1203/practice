class OrderRepository:

    def __init__(self, db):
        self.db = db
        self.orders = []

    def save(self, order):

        self.orders.append(order)

        self.db.execute(
            f"INSERT INTO orders VALUES ({order})"
        )