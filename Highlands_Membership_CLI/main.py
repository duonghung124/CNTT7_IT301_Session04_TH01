from tich_diem import total_points, count_big, largest, tier


# Lịch sử hóa đơn mẫu, sắp xếp từ cũ đến mới.
bills = [45000, 120000, 59000, 35000, 210000, 65000]


def format_money(amount):
    """Định dạng số tiền theo cách viết có dấu chấm phân cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".") + "đ"


def read_integer(prompt):
    """Đọc số nguyên; trả về None nếu dữ liệu không phải số nguyên."""
    value = input(prompt).strip()
    try:
        # Chỉ chấp nhận chuỗi biểu diễn số nguyên.
        if value == "":
            return None
        return int(value)
    except ValueError:
        return None


def show_history():
    """In lịch sử hóa đơn, tổng điểm và hạng thẻ."""
    if len(bills) == 0:
        print("Chưa có hóa đơn nào.")
        return

    for index, bill in enumerate(bills, start=1):
        print(f"{index}. {format_money(bill)}")

    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def add_bill():
    """Kiểm tra và thêm hóa đơn vào cuối danh sách."""
    amount = read_integer("Số tiền hóa đơn (đồng): ")
    if amount is None or amount < 1000 or amount > 5000000:
        print("Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
        return

    bills.append(amount)
    points = total_points(bills)
    print(f"Đã thêm hóa đơn {format_money(amount)}. Điểm mới: {points}.")


def show_big_bill_count():
    """Đếm hóa đơn đạt ngưỡng do người dùng nhập."""
    threshold = read_integer("Ngưỡng (đồng): ")
    if threshold is None or threshold <= 0:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return

    count = count_big(bills, threshold)
    print(f"Có {count} hóa đơn từ {format_money(threshold)} trở lên.")


def show_largest_bill():
    """In hóa đơn lớn nhất hoặc thông báo khi lịch sử rỗng."""
    biggest = largest(bills)
    if biggest is None:
        print("Chưa có hóa đơn nào.")
        return

    print(f"Hóa đơn lớn nhất: {format_money(biggest)}")


def show_menu():
    """In menu chức năng."""
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def main():
    """Điều khiển menu cho đến khi người dùng chọn thoát."""
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_history()
        elif choice == "2":
            add_bill()
        elif choice == "3":
            show_big_bill_count()
        elif choice == "4":
            show_largest_bill()
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
