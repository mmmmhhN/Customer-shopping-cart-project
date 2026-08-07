class Shoppingcart:
    def __init__(self):
        self.items = {}

    def add(self, item):
        self.items[item.capitalize()] = self.items.get(item.capitalize(), 0)+1

    def remov(self, item):
        del self.items[item.capitalize()]
