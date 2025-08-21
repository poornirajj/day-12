# MenuItem class
class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

# Customer class
class Customer:
    def __init__(self, name):
        self.name = name

# Order class - composition (has MenuItems)
class Order:
    def __init__(self, customer):
        self.customer = customer
        self.items = {}  # {MenuItem: quantity}

    def add_item(self, item: MenuItem, quantity: int):
        if not Bill.validate_quantity(quantity):
            return f"Invalid quantity: {quantity}"
        if item in self.items:
            self.items[item] += quantity
        else:
            self.items[item] = quantity
        return f"Added {quantity} x {item.name}"

    def remove_item(self, item: MenuItem):
        if item in self.items:
            del self.items[item]
            return f"Removed {item.name}"
        return f"{item.name} not found in order"

    def get_total(self):
        return sum(item.price * qty for item, qty in self.items.items())

# Bill class - has class variable for tax and static validation
class Bill:
    tax_rate = 0.10  # 10% tax as class variable

    @staticmethod
    def validate_quantity(qty):
        return qty > 0

    @classmethod
    def set_tax_rate(cls, new_rate):
        cls.tax_rate = new_rate

    def __init__(self, order: Order):
        self.order = order

    def generate_bill(self):
        lines = []
        subtotal = self.order.get_total()
        tax = subtotal * Bill.tax_rate
        total = subtotal + tax

        lines.append(f"Customer: {self.order.customer.name}")
        lines.append("Items:")
        for item, qty in self.order.items.items():
            lines.append(f"  {item.name} x {qty} = ₹{item.price * qty}")
        lines.append(f"Subtotal: ₹{subtotal:.2f}")
        lines.append(f"Tax ({Bill.tax_rate*100:.0f}%): ₹{tax:.2f}")
        lines.append(f"Total Amount: ₹{total:.2f}")
        return "\n".join(lines)
