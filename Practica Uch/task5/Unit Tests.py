import UserValidator
import InventoryService
import PriceCalculator
import OrderRepository
import NotificationService
import OrderService
import NoDiscount
import create_order




import pytest
from unittest.mock import Mock

def test_create_order():

    db = Mock()
    smtp = Mock()

    users = {1: {"email":"test@mail.com", "banned":False}}

    inventory = {
        1: {"price":100, "stock":5}
    }

    validator = UserValidator(users)
    inv_service = InventoryService(inventory)
    calc = PriceCalculator(inventory, 0.2)

    repo = OrderRepository(db)
    notif = NotificationService(smtp)

    service = OrderService(
        validator,
        inv_service,
        calc,
        repo,
        notif
    )

    order = service.create_order(
        1,
        {1:1},
        NoDiscount()
    )

    assert order["total"] == 120