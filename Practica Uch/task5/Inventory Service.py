class InventoryService:

    def __init__(self, inventory):
        self.inventory = inventory

    def validate_items(self, items):

        for item_id, qty in items.items():

            if item_id not in self.inventory:
                raise Exception("Item not found")

            if self.inventory[item_id]['stock'] < qty:
                raise Exception("Not enough stock")

    def deduct(self, items):

        for item_id, qty in items.items():
            self.inventory[item_id]['stock'] -= qty