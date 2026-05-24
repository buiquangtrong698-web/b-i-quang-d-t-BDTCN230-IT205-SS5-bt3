number_class = int(input("Số lớp học: "))
i = 0
if number_class <= 0:
    print("Số lượng lớp học không hợp lệ")
    exit()
else:
    while i < number_class:
        i += 1
        print(f"Nhập thông tin lớp: {i}")
        row = int(input("Nhập số hàng: "))
        chair = int(input("Nhập số ghế 1 hàng: "))
        
        if row <= 0:
            print("Lỗi: Số hàng không hợp lệ. Không xử lý lớp này")
            continue
        elif chair <= 0:
            print("Lỗi: Số ghế không hợp lệ")
            continue
        elif chair > 10 or row > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            continue
        else:
            for u in range(row):
                for j in range(chair):
                    print("*", end = "")
                print()