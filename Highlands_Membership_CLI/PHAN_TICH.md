# PHÂN TÍCH — Highlands Membership CLI

## 1. Dữ liệu và quy tắc

- Lịch sử hóa đơn là một danh sách số nguyên, theo thứ tự cũ trước, mới sau.
- Điểm của một hóa đơn bằng `số tiền // 10000`.
- Tổng điểm là tổng điểm của tất cả hóa đơn.
- Hạng thẻ: Thành viên dưới 50 điểm; Bạc từ 50; Vàng từ 100; Kim cương từ 200.
- Ba phép tính `total_points`, `count_big`, `largest` dùng đệ quy, không dùng vòng lặp và không sửa danh sách.

## 2. Input/Output từng chức năng

| Chức năng | Input | Output thường | Trường hợp đặc biệt / lỗi |
|---|---|---|---|
| 1. Xem lịch sử và điểm | Không có | In từng hóa đơn theo số thứ tự; in tổng điểm và hạng | Danh sách rỗng: `Chưa có hóa đơn nào.` |
| 2. Thêm hóa đơn | Số tiền nguyên từ 1.000 đến 5.000.000 | Thêm cuối danh sách; in số tiền và tổng điểm mới | Không phải số nguyên hoặc ngoài khoảng: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`; không thêm dữ liệu |
| 3. Đếm hóa đơn lớn | Ngưỡng là số nguyên dương | Đếm hóa đơn có giá trị `>=` ngưỡng | Ngưỡng không phải số nguyên dương: `Lỗi: Ngưỡng phải là số nguyên dương` |
| 4. Hóa đơn lớn nhất | Không có | In hóa đơn lớn nhất | Danh sách rỗng: `Chưa có hóa đơn nào.` |
| 5. Thoát | Chọn `5` | `Cảm ơn quý khách. Hẹn gặp lại!` | Kết thúc chương trình |
| Menu sai | Chuỗi lựa chọn | Không thực hiện chức năng | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiển thị menu lại |

### Ví dụ với dữ liệu mẫu

`[45000, 120000, 59000, 35000, 210000, 65000]`

- Điểm: `4 + 12 + 5 + 3 + 21 + 6 = 51`.
- Hạng: `Bạc`.
- Với ngưỡng 60.000đ, có 4 hóa đơn đạt ngưỡng: 120.000đ, 210.000đ và 65.000đ? Lưu ý 65.000đ cũng đạt, nên tổng cộng là **3** hóa đơn (120.000đ, 210.000đ, 65.000đ).

## 3. Luồng chương trình

1. Khởi tạo danh sách hóa đơn mẫu.
2. Hiển thị menu và nhận lựa chọn.
3. Nếu chọn 1, in lịch sử; nếu rỗng thì in thông báo rỗng.
4. Nếu chọn 2, đọc số tiền, kiểm tra kiểu và giới hạn; hợp lệ thì thêm vào cuối danh sách và tính lại điểm.
5. Nếu chọn 3, đọc ngưỡng, kiểm tra số nguyên dương rồi đếm hóa đơn đạt ngưỡng.
6. Nếu chọn 4, tìm và in hóa đơn lớn nhất; nếu danh sách rỗng thì báo chưa có hóa đơn.
7. Nếu chọn 5, in lời chào tạm biệt và kết thúc.
8. Nếu lựa chọn không thuộc 1–5, in thông báo lỗi và quay lại menu.

## 4. Thiết kế các hàm đệ quy

### 4.1. `total_points(bills)`

- **Cơ sở:** danh sách rỗng thì trả về `0`.
- **Bước đệ quy:** lấy điểm của phần tử đầu `bills[0] // 10000`, cộng với `total_points(bills[1:])`.
- **Dừng:** mỗi lần gọi bỏ đi đúng một phần tử; độ dài danh sách giảm dần về 0.

Chuỗi lời gọi với `[45000, 120000, 59000]`:

```text
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + 12 + total_points([59000])
= 4 + 12 + 5 + total_points([])
= 4 + 12 + 5 + 0
= 21
```

### 4.2. `count_big(bills, threshold)`

- **Cơ sở:** danh sách rỗng thì trả về `0`.
- **Bước đệ quy:** cộng `1` nếu phần tử đầu `>= threshold`, ngược lại cộng `0`; sau đó gọi lại với phần còn lại.
- **Dừng:** danh sách ngắn đi một phần tử sau mỗi lần gọi, cuối cùng thành danh sách rỗng.

### 4.3. `largest(bills)`

- **Cơ sở:** danh sách rỗng trả `None`; danh sách có một phần tử trả chính phần tử đó.
- **Bước đệ quy:** tìm số lớn nhất trong phần còn lại, so sánh với phần tử đầu và trả về số lớn hơn.
- **Dừng:** mỗi lần gọi bỏ phần tử đầu; cuối cùng danh sách còn một phần tử hoặc rỗng.

## 5. Nếu có 5.000 hóa đơn thì sao?

Mỗi hóa đơn tạo thêm một tầng lời gọi đệ quy. Với khoảng 5.000 phần tử, Python thường vượt giới hạn độ sâu đệ quy mặc định (thường khoảng 1.000 tầng), dẫn đến `RecursionError`. Vì vậy các hàm đệ quy đúng yêu cầu bài tập nhưng không phù hợp với danh sách rất lớn. Trong ứng dụng thực tế nên dùng vòng lặp hoặc cách xử lý phù hợp hơn; trong bài này vẫn giữ đệ quy theo yêu cầu.
