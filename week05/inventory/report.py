from .product import Product

def inventory_total(products: list[Product]) -> float:
	return sum(p.stock_value() for p in products)
    
# โมดูลฟังก์ชันคำนวณและสรุปรายงานคลังสินค้า