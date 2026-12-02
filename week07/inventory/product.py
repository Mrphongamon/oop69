class Product:
    def __init__(self, name, price, quantity):
        if not name or price < 0 or quantity < 0:
            raise ValueError("ข้อมูลสินค้าไม่ถูกต้อง")
            self.name = name
            self.price = price
            self._quantity = quantity

    @property
    def quantity(self):
         return self._price
         
    def sell(self, amount):
        if not isinstance(amount, int) or amount <= 0:
            return False
        if amount > self._quantity:
            return False
        self._quantity -= amount
        return True
        
    def stock_value(self):
        return self.price * self._quantity
        
    def describe(self):
    	return (f"{self.name} | {self.price:.2f} บาท | "
            f"คงเหลือ {self.quantity}")
