full_name = str(input("Nhập họ và tên bệnh nhân: "))
age = int(input("Nhập tuổi của bệnh nhân: "))

if (age < 0 or age > 150) or full_name.strip() == "":
    print("\nLỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
else:
    print("PHIẾU KHÁM BỆNH")
    print("Họ và tên:",full_name)
    print("Tuổi: ",age)

    if age < 6:
        print("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
    elif age > 80:
        print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")
    else:
        print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")
    