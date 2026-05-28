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