class Product:
    def __init__(self, name: str, price: float, stock: int):
        self.name = name
        self.__price = float(price)
        self.__stock = stock

    @property
    def stock(self) -> int:
        return self.__stock

    @property
    def price(self) -> float:
        return self.__price

    @property
    def is_low_stock(self) -> bool:
        return self.__stock <= 3

    def stock_value(self) -> float:
        return self.price * self.stock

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

    def show_info(self) -> str:
        status = " (ใกล้หมด!)" if self.is_low_stock else ""
        return f"{self.name}: {self.price:.2f} บาท / คงเหลือ {self.stock} ชิ้น{status}"

        # คลาส Product สำหรับจัดการข้อมูลสินค้า กฎธุรกิจ และ Encapsulation