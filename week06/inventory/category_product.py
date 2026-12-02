from .product import Product

class CategoryProduct(Product):
    def __init__(self, name, price, stock, category):
        super().__init__(name, price, stock)
        self.category = category
        
    def show_info(self):
        base_text = super().show_info()  # ดึงข้อความจากคลาสแม่ (Product) มาใช้ก่อน
        return f"{base_text} | หมวดหมู่: {self.category}"  # ต่อข้อความหมวดหมู่เพิ่มเข้าไป