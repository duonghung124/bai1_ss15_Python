
inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    """Cộng thêm số lượng hàng vào kho."""
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def process_sale(quantity):
    """Kiểm tra kho trước khi bán."""
    global inventory_stock
    if quantity <= 0:
        print("Lỗi: Dữ liệu nhập vào phải lớn hơn 0.")
        return False
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return False
    return True

def calculate_final_price(quantity, price):
    """
    Tính toán giá trị đơn hàng sau giảm giá và thuế.
    :param quantity: Số lượng mua
    :param price: Đơn giá
    :return: Tổng tiền cuối cùng
    """
    subtotal = quantity * price
    discount = 0
    if subtotal >= 1000:
        discount = subtotal * 0.1
    
    after_discount = subtotal - discount
    tax = after_discount * 0.08
    final_total = after_discount + tax
    
    print(f"-> Hóa đơn chi tiết:\nSố lượng: {quantity} | Đơn giá: ${price}")
    print(f"Tạm tính: ${subtotal}")
    print(f"Giảm giá (10%): ${discount}")
    print(f"Thuế VAT (8%): ${tax}")
    print(f"Tổng thanh toán: ${final_total}")
    
    return final_total

def print_report():
    """In báo cáo trạng thái kho hàng và doanh thu."""
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")

def main():
    global inventory_stock, total_revenue
    while True:
        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1':
            try:
                amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
                if amount <= 0: print("Dữ liệu nhập vào phải lớn hơn 0.")
                else: add_stock(amount)
            except ValueError: print("Lỗi: Vui lòng nhập số nguyên.")
            
        elif choice == '2':
            try:
                qty = int(input("Nhập số lượng mua: "))
                price = float(input("Nhập đơn giá ($): "))
                if process_sale(qty):
                    if price <= 0:
                        print("Lỗi: Đơn giá phải lớn hơn 0.")
                        continue
                    final_total = calculate_final_price(qty, price)
                    inventory_stock -= qty
                    total_revenue += final_total
                    print("Đã bán thành công!")
            except ValueError: print("Lỗi: Dữ liệu nhập vào không hợp lệ.")
            
        elif choice == '3':
            print_report()
            
        elif choice == '4':
            print("Thoát chương trình. Tạm biệt!")
            break
        else:
            print("Chức năng không hợp lệ, vui lòng chọn lại.")

if __name__ == "__main__":
    main()