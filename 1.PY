#LỖI:Việc gán trực tiếp order_table1.total_amount = 0 từ bên ngoài đang vi phạm tính đóng gói trong OOP
#Để ngăn chặn việc truy cập và gán giá trị tự do từ bên ngoài, ta cần đổi tên thuộc tính total_amount ->self.__total_amount

class CoffeeOrder:
    # Class Attribute
    vat_rate = 0.10
    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0
    @property
    def total_amount(self):
        return self.__total_amount
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price
    def calculate_final_bill(self):
        return self.__total_amount * (1 + self.vat_rate)
    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate

order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

order_table1.add_item(50000)
order_table2.add_item(30000)

print("=== Trước khi đổi VAT ===")
print(f"Bàn 1: {order_table1.calculate_final_bill()} VNĐ")
print(f"Bàn 2: {order_table2.calculate_final_bill()} VNĐ")

# Thử gian lận
order_table1.total_amount = 0