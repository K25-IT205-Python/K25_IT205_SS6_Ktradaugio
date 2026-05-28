stock = int(input("Nhập vào số lượng tồn kho:"))

if stock >= 50:
    print("Tình trạng: Hàng đầy kho")
elif 10<=stock < 50:
    print("Tình trạng: Mức an toàn")
elif stock < 10:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm.")

        