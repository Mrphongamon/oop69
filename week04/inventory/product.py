class Product:
    def __init__(self, name: str, price: float, stock: int):
        self.name = name
        self._category = "เครื่องเขียน"
        self.__price = 1.0
        
        # ตรวจสอบ stock ให้เป็น int >= 0 (ไม่ใช่ bool)
        if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
            raise ValueError("Stock ต้องเป็นจำนวนเต็มที่มากกว่าหรือเท่ากับ 0")
        self.__stock = stock
        self.price = price

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, value: float):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("ราคาต้องเป็นตัวเลขที่มากกว่า 0")
        self.__price = float(value)

    @property
    def stock(self) -> int:
        return self.__stock

    @property
    def is_low_stock(self) -> bool:
        return self.__stock <= 3

    def sell(self, qty: int) -> bool:
        if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
            return False
        if qty > self.__stock:
            return False
        self.__stock -= qty
        return True

    def restock(self, qty: int) -> bool:
        if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
            return False
        self.__stock += qty
        return True

    def stock_value(self) -> float:
        return self.price * self.stock

    def show_info(self) -> str:
        status = " (ใกล้หมด!)" if self.is_low_stock else ""
        return (f"{self.name}: {self.price:.2f} บาท / "
                f"คงเหลือ {self.stock} ชิ้น{status}")