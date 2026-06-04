# 1. Business Class Object
class Product:
    def __init__(self, product_id: int, name: str, price: float):
        self.product_id = product_id
        self.name = name
        self.price = max(0.0, price)  # Logical safeguard against negative prices

    # 2. Business Object Method + Arithmetic
    def get_discounted_price(self, discount_percent: float) -> float:
        if not (0 <= discount_percent <= 100):
            raise ValueError("Discount must be between 0 and 100")
        return self.price * (1 - (discount_percent / 100))


# 3. Cross-Referenced Class Object (Cart contains Products)
class ShoppingCart:
    def __init__(self, user_id: int):
        self.user_id = user_id
        self.items = [] 
        self.is_locked = False

    # 4. State Mutation Method
    def add_item(self, product: Product):
        if self.is_locked:
            raise PermissionError("Cannot add items to a locked cart.")
        self.items.append(product)

    # 5. Business Object Method
    def calculate_total(self) -> float:
        return sum(item.price for item in self.items)

    # 6. State Mutation + Logical Check
    def checkout(self) -> float:
        if not self.items:
            raise ValueError("Cart is empty.")
        
        self.is_locked = True
        return self.calculate_total()