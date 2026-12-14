"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""
from don_thuoc import make_orders, money, add_order, cancel_order, drop_cancelled, merge_duplicates, reverse_in_place


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: "<i>. <mã> | <trạng thái> | <tiền>" từng đơn, rồi "Tổng: <n> đơn"; rỗng in "Chưa có đơn nào."."""
    if not orders:
        print("Chưa có đơn nào.")
        return
    for i, (code, status, amount) in enumerate(orders, 1):
        print(f"{i}. {code} | {status} | {money(amount)}")
    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Chức năng 4, menu phụ: 1 bỏ đơn hủy, 2 gộp đơn trùng liền nhau, 3 đảo thứ tự (mới nhất lên đầu)."""
    print("1. Bỏ đơn hủy")
    print("2. Gộp đơn trùng liền nhau")
    print("3. Đảo thứ tự (mới nhất lên đầu)")
    sub = input("Chọn thao tác dọn: ").strip()
    if sub == "1":
        removed = drop_cancelled(orders)
        print(f"Đã bỏ {removed} đơn hủy. Còn {len(orders)} đơn.")
    elif sub == "2":
        removed = merge_duplicates(orders)
        print(f"Đã gộp {removed} đơn trùng. Còn {len(orders)} đơn.")
    elif sub == "3":
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    orders = make_orders()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                show_orders(orders)
            elif choice == "2":
                code = input("Nhập mã đơn (PCxxxx): ")
                amount_text = input("Nhập số tiền: ")
                order = add_order(orders, code, amount_text)
                print(f"Đã nhận đơn {order[0]} ({money(order[2])}).")
            elif choice == "3":
                code = input("Nhập mã đơn cần hủy: ")
                count = cancel_order(orders, code)
                print(f"Đã hủy {count} đơn.")
            elif choice == "4":
                clean_menu(orders)
            elif choice == "5":
                print("Đã chốt danh sách đơn. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()
