# Người dùng nhập:
# Số lượng nhân viên
# Tên nhân viên
# Số ngày làm việc trong tháng
# Kiểu dữ liệu:
# employee_count: int
# employee_name: str
# working_days: int
# Số ngày làm hợp lệ:
# 0 đến 22
# Output
# Chương trình cần in:
# Tên nhân viên
# Biểu đồ ngày làm việc bằng dấu *
# Mức độ làm việc
# Thông báo nếu dữ liệu không hợp lệ
# Thông báo nếu nhân viên nghỉ toàn bộ tháng

# Nhập số lượng nhân viên cần kiểm tra
employee_count = int(input("Nhập số lượng nhân viên: "))

# Kiểm tra số lượng nhân viên hợp lệ
if employee_count <= 0:
    print("Số lượng nhân viên không hợp lệ")
else:
    # Duyệt qua từng nhân viên
    for employee_index in range(1, employee_count + 1):
        print(f"\n--- Nhân viên {employee_index} ---")

        # Nhập thông tin nhân viên
        employee_name = input("Nhập tên nhân viên: ")
        working_days = int(input("Nhập số ngày làm việc trong tháng: "))

        # Kiểm tra dữ liệu hợp lệ
        if working_days < 0 or working_days > 22:
            print("Dữ liệu không hợp lệ")
            continue

        print(f"Tên nhân viên: {employee_name}")

        # Kiểm tra nhân viên nghỉ toàn bộ tháng
        if working_days == 0:
            print("Nhân viên nghỉ toàn bộ tháng")

        # Hiển thị biểu đồ ngày làm việc bằng nested loop
        print("Biểu đồ ngày làm việc:")

        for row in range(1):
            for day in range(working_days):
                print("*", end="")
            print()

        # Thống kê mức độ làm việc
        if working_days >= 18:
            print("Mức độ: Làm việc chăm chỉ")
        elif working_days < 10:
            print("Mức độ: Làm việc ít")
        else:
            print("Mức độ: Làm việc bình thường")