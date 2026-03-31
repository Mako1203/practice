class OrderService:

    def __init__(self,
                 user_validator,
                 inventory_service,
                 price_calculator,
                 repository,
                 notification):

        self.user_validator = user_validator
        self.inventory = inventory_service
        self.price_calculator = price_calculator
        self.repository = repository
        self.notification = notification

    def create_order(self, user_id, items, discount):

        self.user_validator.validate(user_id)

        self.inventory.validate_items(items)

        total = self.price_calculator.calculate(items, discount)

        self.inventory.deduct(items)

        order = {
            "id": len(self.repository.orders) + 1,
            "user": user_id,
            "items": items,
            "total": total
        }

        self.repository.save(order)

        return order