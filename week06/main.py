from inventory.product import Product
from inventory.category_product import CategoryProduct
from inventory.report import inventory_total
 
book = Product("สมุด", 35, 10)
pen = CategoryProduct("ปากกา", 20, 5, "เครื่องเขียน")
eraser = CategoryProduct("ยางลบ", 5, 20, "เครื่องเขียน")  # <-- เพิ่มสินค้าใหม่ตรงนี้

products = [book, pen, eraser]  # <-- เพิ่ม eraser ลงในลิสต์
 
print("เป็น Product:", isinstance(pen, Product))
print(book.show_info())
print(pen.show_info())
print(eraser.show_info())       # <-- ทดลองปริ้นท์ดูข้อมูล
print(f"มูลค่ารวมเริ่มต้น: {inventory_total(products):.2f}")
print("ขายปากกา 2 ชิ้น:", pen.sell(2))
print(f"มูลค่ารวมหลังขาย: {inventory_total(products):.2f}")
print("เติมปากกา 1 ชิ้น:", pen.restock(1))
print(f"มูลค่ารวมหลังเติม: {inventory_total(products):.2f}")
print("ขายปากกา 99 ชิ้น:", pen.sell(99))
print(f"มูลค่ารวมสุดท้าย: {inventory_total(products):.2f}")