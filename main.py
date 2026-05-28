# Câu 1
# Nhập số lượng tồn kho
so_luong = int(input("Nhập số lượng tồn kho: "))

# Phân loại tình trạng hàng hóa
if so_luong >= 50:
    print("Tình trạng: Hàng đầy kho")

elif so_luong >= 10:
    print("Tình trạng: Mức an toàn")

else:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")

# Câu 2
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

# Câu 3
# Tồn kho ban đầu
ton_kho = 100

# Vòng lặp nhập số lượng xuất kho
while True:
    so_luong_xuat = int(input("Nhập số lượng muốn xuất: "))

    # Kiểm tra số âm
    if so_luong_xuat < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
        continue

    # Kiểm tra vượt tồn kho
    if so_luong_xuat > ton_kho:
        print("Kho không đủ hàng, vui lòng nhập lại!")
        continue

    # Xuất kho hợp lệ
    ton_kho -= so_luong_xuat

    print("=> Xuất kho thành công!")
    print("Tồn kho còn lại:", ton_kho)

    break