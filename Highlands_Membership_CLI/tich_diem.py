# Các hàm xử lý điểm và lịch sử hóa đơn của hội viên.

# Ngưỡng điểm để xác định hạng thẻ.
def tier(points):
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"


# Tính tổng điểm bằng đệ quy, không làm thay đổi danh sách.
def total_points(bills):
    if len(bills) == 0:
        return 0
    return bills[0] // 10000 + total_points(bills[1:])


# Đếm số hóa đơn có giá trị lớn hơn hoặc bằng ngưỡng bằng đệ quy.
def count_big(bills, threshold):
    if len(bills) == 0:
        return 0
    current_count = 1 if bills[0] >= threshold else 0
    return current_count + count_big(bills[1:], threshold)


# Tìm hóa đơn lớn nhất bằng đệ quy; danh sách rỗng trả về None.
def largest(bills):
    if len(bills) == 0:
        return None
    if len(bills) == 1:
        return bills[0]

    largest_rest = largest(bills[1:])
    if bills[0] > largest_rest:
        return bills[0]
    return largest_rest
