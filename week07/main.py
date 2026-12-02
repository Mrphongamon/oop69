from inventory import Product, DiscountedProduct
from inventory import SpecialProduct
 
 
def main():
    item = Product("สมุด", 35, 10)
    print("T1", item.stock_value())
    print("T2", item.sell(2), item.stock_value())
 
    discount = DiscountedProduct("สมุดพิเศษ", 35, 10, 10)
    print("T3", f"{discount.discounted_price():.2f}")
    print("T4", isinstance(discount, Product))
 
    special = SpecialProduct("สมุดพิเศษ", 35, 10, 10)
    print("T5", special.describe())
    print("T6", " -> ".join(
        cls.__name__ for cls in SpecialProduct.mro()))
 
 
if __name__ == "__main__":
	main()
