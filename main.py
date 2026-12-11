
"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in 'Lỗi: <thông báo>'."""
    templates = make_templates()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            # Hiển thị toàn bộ mẫu đang có.
            for i in range(len(templates)):
                print(f"{i + 1}. {templates[i]}")

        elif choice == "2":
            # Nhập và thêm mẫu mới.
            text = input("Mẫu in: ")

            try:
                add_template(templates, text)
                print(f"Đã thêm mẫu {len(templates)}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            # Menu phụ kiểm tra mẫu.
            while True:
                print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
                sub_choice = input("Chọn cách kiểm tra: ").strip()

                if sub_choice == "1" or sub_choice == "2":
                    break

                print("Lựa chọn không hợp lệ.")

            text = input("Mẫu in: ")
            error = check_template(text)

            if sub_choice == "1":
                if error is None:
                    print("Hợp lệ")
                else:
                    print("Không hợp lệ")

            else:
                if error is None:
                    print("Hợp lệ")
                else:
                    print(error)

        elif choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
