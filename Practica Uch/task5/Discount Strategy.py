

from abc import ABC, abstractmethod

class DiscountStrategy(ABC):

    @abstractmethod
    def apply(self, total):
        pass


class NoDiscount(DiscountStrategy):
    def apply(self, total):
        return total


class Save10Discount(DiscountStrategy):
    def apply(self, total):
        return total * 0.9


class Save20Discount(DiscountStrategy):
    def apply(self, total):
        return total * 0.8