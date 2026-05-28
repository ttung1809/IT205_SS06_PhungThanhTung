# Khởi tạo tổng số hàng lỗi
tong_hang_loi = 0

# Vòng lặp nhập dữ liệu
while True:
    so_luong_loi = int(input("Nhập số lượng hàng lỗi của quầy (-1 để kết thúc): "))

    # Kiểm tra điều kiện kết thúc
    if so_luong_loi == -1:
        break

    # Cộng dồn số lượng hàng lỗi
    tong_hang_loi += so_luong_loi

# In kết quả
print("Tổng số hàng lỗi thu hồi trong ngày là:", tong_hang_loi)