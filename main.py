class InventoryManager:
    def __init__(self):
        self.inventory = {}

    def add_item(self, item_name, quantity):
        if item_name in self.inventory:
            self.inventory[item_name] += quantity
        else:
            self.inventory[item_name] = quantity

    def remove_item(self, item_name, quantity):
        if item_name in self.inventory:
            if self.inventory[item_name] >= quantity:
                self.inventory[item_name] -= quantity
            else:
                print("Not enough quantity in stock")
        else:
            print("Item not found in inventory")

    def update_item(self, item_name, new_quantity):
        if item_name in self.inventory:
            self.inventory[item_name] = new_quantity
        else:
            print("Item not found in inventory")

    def get_item_quantity(self, item_name):
        if item_name in self.inventory:
            return self.inventory[item_name]
        else:
            return 0

    def print_inventory(self):
        for item, quantity in self.inventory.items():
            print(f"Item: {item}, Quantity: {quantity}")


class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Order:
    def __init__(self):
        self.items = {}

    def add_item(self, item, quantity):
        if item.name in self.items:
            self.items[item.name]["quantity"] += quantity
        else:
            self.items[item.name] = {"item": item, "quantity": quantity}

    def remove_item(self, item_name, quantity):
        if item_name in self.items:
            if self.items[item_name]["quantity"] >= quantity:
                self.items[item_name]["quantity"] -= quantity
            else:
                print("Not enough quantity in order")
        else:
            print("Item not found in order")

    def update_item(self, item_name, new_quantity):
        if item_name in self.items:
            self.items[item_name]["quantity"] = new_quantity
        else:
            print("Item not found in order")

    def get_item_quantity(self, item_name):
        if item_name in self.items:
            return self.items[item_name]["quantity"]
        else:
            return 0

    def print_order(self):
        for item_name, item_info in self.items.items():
            print(f"Item: {item_name}, Quantity: {item_info['quantity']}, Price: {item_info['item'].price}")


def main():
    inventory_manager = InventoryManager()
    order = Order()

    item1 = Item("Apple", 1.0)
    item2 = Item("Banana", 0.5)

    inventory_manager.add_item("Apple", 100)
    inventory_manager.add_item("Banana", 50)

    order.add_item(item1, 10)
    order.add_item(item2, 20)

    inventory_manager.remove_item("Apple", 10)
    inventory_manager.remove_item("Banana", 20)

    print("Inventory:")
    inventory_manager.print_inventory()

    print("Order:")
    order.print_order()


if __name__ == "__main__":
    main()