from inventory.product import Product
from inventory.report import inventory_total
 
products = [
	Product("สมุด", 35, 10),
	Product("ปากกา", 20, 5)
]
 
for item in products:
	print(item.show_info())
 
print(f"มูลค่ารวมก่อนขาย: {inventory_total(products):.2f} บาท")
print("ขายสมุด 99 ชิ้น:", products[0].sell(99))
print(f"มูลค่ารวมหลังขาย: {inventory_total(products):.2f} บาท")

# ไฟล์โปรแกรมหลักสำหรับเรียกใช้งานและทดสอบระบบ