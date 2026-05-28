total_bad_product = 0

while True:
    quantity = int(input("Nhập số lượng hàng lỗi của quầy:"))
    if quantity == -1:
        print("Chương trình đã thống kê xong!")
        break;
    else:
        total_bad_product += quantity

print("Tổng số hàng lỗi hôm nay là :",total_bad_product)
