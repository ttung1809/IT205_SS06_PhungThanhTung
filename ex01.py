# Nhập số lượng tồn kho
so_luong = int(input("Nhập số lượng tồn kho: "))

# Phân loại tình trạng hàng hóa
if so_luong >= 50:
    print("Tình trạng: Hàng đầy kho")

elif so_luong >= 10:
    print("Tình trạng: Mức an toàn")

else:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")