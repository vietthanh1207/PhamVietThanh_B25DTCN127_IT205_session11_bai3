danh_sach_san_pham = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    lua_chon = input("Nhập lựa chọn: ")

    if lua_chon == "1":
        if len(danh_sach_san_pham) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for vi_tri, san_pham in enumerate(danh_sach_san_pham, start=1):
                print(
                    f"{vi_tri}. Mã SP: {san_pham['product_id']} | "
                    f"Tên: {san_pham['product_name']} | "
                    f"Giá: {san_pham['price']} | "
                    f"Số lượng: {san_pham['quantity']}"
                )

    elif lua_chon == "2":
        ma_san_pham = input("Nhập mã sản phẩm: ").strip().upper()

        bi_trung = False

        for san_pham in danh_sach_san_pham:
            if san_pham["product_id"] == ma_san_pham:
                bi_trung = True
                break

        if bi_trung:
            print("Mã sản phẩm bị trùng")
            continue

        ten_san_pham = input("Nhập tên sản phẩm: ")

        gia_san_pham = input("Nhập giá sản phẩm: ")
        so_luong = input("Nhập số lượng sản phẩm: ")

        if not gia_san_pham.isdigit() or int(gia_san_pham) <= 0:
            print("Giá không hợp lệ")
            continue

        if not so_luong.isdigit() or int(so_luong) <= 0:
            print("Số lượng không hợp lệ")
            continue

        san_pham_moi = {
            "product_id": ma_san_pham,
            "product_name": ten_san_pham,
            "price": int(gia_san_pham),
            "quantity": int(so_luong)
        }

        danh_sach_san_pham.append(san_pham_moi)
        print("Thêm sản phẩm thành công")

    elif lua_chon == "3":
        ma_san_pham = input(
            "Nhập mã sản phẩm cần cập nhật: "
        ).strip().upper()

        tim_thay = False

        for san_pham in danh_sach_san_pham:
            if san_pham["product_id"] == ma_san_pham:
                tim_thay = True

                ten_moi = input("Nhập tên mới: ")
                gia_moi = input("Nhập giá mới: ")
                so_luong_moi = input("Nhập số lượng mới: ")

                if not gia_moi.isdigit() or int(gia_moi) <= 0:
                    print("Giá không hợp lệ")
                    break

                if not so_luong_moi.isdigit() or int(so_luong_moi) <= 0:
                    print("Số lượng không hợp lệ")
                    break

                san_pham["product_name"] = ten_moi
                san_pham["price"] = int(gia_moi)
                san_pham["quantity"] = int(so_luong_moi)

                print("Cập nhật sản phẩm thành công")
                break

        if not tim_thay:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")

    elif lua_chon == "4":
        ma_san_pham = input(
            "Nhập mã sản phẩm cần xóa: "
        ).strip().upper()

        tim_thay = False

        for san_pham in danh_sach_san_pham:
            if san_pham["product_id"] == ma_san_pham:
                danh_sach_san_pham.remove(san_pham)
                tim_thay = True
                print("Xóa sản phẩm thành công")
                break

        if not tim_thay:
            print("Không tìm thấy mã sản phẩm cần xoá!")

    elif lua_chon == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")