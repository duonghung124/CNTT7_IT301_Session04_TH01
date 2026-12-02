import subprocess
import sys
import unittest

from tich_diem import total_points, count_big, largest, tier


class TestHighlandsMembership(unittest.TestCase):
    def test_total_points(self):
        self.assertEqual(total_points([45000, 120000, 59000]), 21)
        self.assertEqual(total_points([]), 0)
        self.assertEqual(total_points([9999, 10000]), 1)

    def test_count_big(self):
        self.assertEqual(count_big([1000, 60000, 60001, 50000], 60000), 2)
        self.assertEqual(count_big([], 1), 0)

    def test_largest(self):
        self.assertEqual(largest([2, 9, 4]), 9)
        self.assertEqual(largest([7]), 7)
        self.assertIsNone(largest([]))

    def test_tier(self):
        self.assertEqual(tier(0), "Thành viên")
        self.assertEqual(tier(50), "Bạc")
        self.assertEqual(tier(100), "Vàng")
        self.assertEqual(tier(200), "Kim cương")

    def test_functions_do_not_change_list(self):
        bills = [45000, 120000, 59000]
        original = bills.copy()
        total_points(bills)
        count_big(bills, 50000)
        largest(bills)
        self.assertEqual(bills, original)

    def test_main_menu_and_invalid_inputs(self):
        user_input = "\n".join([
            "1",       # Xem lịch sử
            "2", "abc",  # Tiền không phải số nguyên
            "2", "999",  # Tiền dưới mức tối thiểu
            "2", "95000",  # Thêm hóa đơn hợp lệ
            "3", "0",   # Ngưỡng sai
            "3", "60000",  # Đếm hóa đơn
            "4",       # Hóa đơn lớn nhất
            "x",       # Menu sai
            "5",       # Thoát
            ""
        ])
        result = subprocess.run(
            [sys.executable, "main.py"],
            input=user_input,
            text=True,
            capture_output=True,
            timeout=10
        )
        output = result.stdout
        self.assertEqual(result.returncode, 0)
        self.assertIn("Điểm: 51 - Hạng: Bạc", output)
        self.assertIn("Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000", output)
        self.assertIn("Đã thêm hóa đơn 95.000đ. Điểm mới: 60.", output)
        self.assertIn("Lỗi: Ngưỡng phải là số nguyên dương", output)
        self.assertIn("Có 4 hóa đơn từ 60.000đ trở lên.", output)
        self.assertIn("Hóa đơn lớn nhất: 210.000đ", output)
        self.assertIn("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", output)
        self.assertIn("Cảm ơn quý khách. Hẹn gặp lại!", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
