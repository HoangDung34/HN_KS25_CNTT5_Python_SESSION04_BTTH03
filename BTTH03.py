total_bill = int(input("Nhập số lượng hóa đơn trong ca: "))

# lặp nhập giá trị cho từng hóa đơn
for bill in range(1, total_bill + 1):
    input_bill = int(input(f"Nhập giá trị hóa đơn thứ {bill}: "))

    if bill == 1:
        max_bill = input_bill
        min_bill = input_bill

    # tìm kiếm max
    if input_bill > max_bill:
        max_bill = input_bill

    # tìm kiếm min
    if input_bill < min_bill:
        min_bill = input_bill

print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {max_bill} VNĐ")
print(f"Hóa đơn có giá trị thấp nhất: {min_bill} VNĐ")