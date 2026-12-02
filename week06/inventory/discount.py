from .product import Product
 
class DiscountedProduct(Product):
    def __init__(self, name, price, quantity,
             	discount_percent):
        super().__init__(name, price, quantity)
        if not 0 <= discount_percent <= 100:
            raise ValueError("ส่วนลดต้องอยู่ในช่วง 0–100")
        self.discount_percent = discount_percent
        
    def discounted_price(self):
        return self.price * (1 - self.discount_percent / 100)
 
 
    def describe(self):
        return (super().describe()
                + f" | ลด {self.discount_percent:g}%")
