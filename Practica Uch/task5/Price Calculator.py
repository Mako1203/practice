import DiscountStrategy 


class PriceCalculator:

    def __init__(self, inventory, tax_rate):
        self.inventory = inventory
        self.tax_rate = tax_rate

    def calculate(self, items, discount: DiscountStrategy):

        total = 0

        for item_id, qty in items.items():
            price = self.inventory[item_id]['price']
            total += price * qty

        total = discount.apply(total)

        return total * (1 + self.tax_rate)