# HỆ THỐNG NHẬP NHÂN VIÊN MỚI

while True:
    new_emp_quantity = int(input("Nhập vào số lượng nhân viên mới: "))
    if (new_emp_quantity > 0):
        print("Ghi nhận thành công")
        break
    else:
        print("Số liệu không hợp lệ! Vui lòng nhập lại")
        