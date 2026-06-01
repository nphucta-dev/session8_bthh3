sender_name = ""
sender_phone = ""
pickup_address = ""
receiver_name = ""
receiver_phone = ""
delivery_address = ""
delivery_note = ""

while True:
    print("\n========== MENU ==========")
    print("1. Nhap du lieu don hang va xem bao cao")
    print("2. Chuan hoa ma don hang")
    print("3. An so dien thoai khach hang")
    print("4. Tim kiem va thay the tu khoa trong ghi chu")
    print("5. Thoat chuong trinh")

    choice = input("Nhap lua chon: ").strip()

    # Bay 6
    if not choice.isdigit():
        print("Lua chon khong hop le!")
        continue

    choice = int(choice)

    # Bay 5
    if choice < 1 or choice > 5:
        print("Lua chon khong hop le!")
        continue

    # ==========================
    # CHUC NANG 1
    # ==========================
    if choice == 1:

        while True:
            sender_name = input("Nhap ten nguoi gui: ")

            if sender_name.strip() == "":
                print("Ten nguoi gui khong duoc bo trong")
            else:
                break

        while True:
            sender_phone = input("Nhap SDT nguoi gui: ")

            if sender_phone.strip() == "":
                print("So dien thoai nguoi gui khong duoc bo trong")
            else:
                break

        while True:
            pickup_address = input("Nhap dia chi lay hang: ")

            if pickup_address.strip() == "":
                print("Dia chi lay hang khong duoc bo trong")
            else:
                break

        while True:
            receiver_name = input("Nhap ten nguoi nhan: ")

            if receiver_name.strip() == "":
                print("Ten nguoi nhan khong duoc bo trong")
            else:
                break

        while True:
            receiver_phone = input("Nhap SDT nguoi nhan: ")

            if receiver_phone.strip() == "":
                print("So dien thoai nguoi nhan khong duoc bo trong")
            else:
                break

        while True:
            delivery_address = input("Nhap dia chi giao hang: ")

            if delivery_address.strip() == "":
                print("Dia chi giao hang khong duoc bo trong")
            else:
                break

        while True:
            delivery_note = input("Nhap ghi chu giao hang: ")

            if delivery_note.strip() == "":
                print("Ghi chu giao hang khong duoc bo trong")
            else:
                break

        # Xu ly du lieu
        sender_name = sender_name.strip().title()
        receiver_name = receiver_name.strip().title()

        pickup_address = " ".join(pickup_address.split())
        delivery_address = " ".join(delivery_address.split())

        delivery_note = delivery_note.strip()

        print("\n===== BAO CAO DON HANG =====")

        print("Ten nguoi gui:", sender_name)
        print("Ten nguoi nhan:", receiver_name)

        print("Dia chi lay hang:", pickup_address)
        print("Dia chi giao hang:", delivery_address)

        print("Ghi chu:", delivery_note)

        print("Do dai ghi chu:", len(delivery_note))

        print(
            "So luong tu trong ghi chu:",
            len(delivery_note.split())
        )

        print(
            "Ghi chu chu thuong:",
            delivery_note.lower()
        )

        print(
            "Ghi chu chu hoa:",
            delivery_note.upper()
        )

    # ==========================
    # CHUC NANG 2
    # ==========================
    elif choice == 2:

        order_code = input(
            "Nhap ma don hang: "
        )

        original_code = order_code

        order_code = order_code.strip().upper()

        order_code = "-".join(
            order_code.split()
        )

        if not order_code.startswith("GRAB-"):
            order_code = "GRAB-" + order_code

        print("\n===== KET QUA =====")
        print("Ma don hang ban dau:", original_code)
        print("Ma don hang sau chuan hoa:", order_code)

    # ==========================
    # CHUC NANG 3
    # ==========================
    elif choice == 3:

        print("\n===== AN SO DIEN THOAI =====")

        # Nguoi gui
        if sender_phone.strip() == "":
            print("So dien thoai nguoi gui khong ton tai")

        elif not sender_phone.isdigit():
            print("So dien thoai nguoi gui khong hop le")

        elif len(sender_phone) != 10:
            print(
                "So dien thoai nguoi gui khong hop le: "
                "So dien thoai phai co dung 10 ky tu"
            )

        else:
            hidden_sender_phone = (
                sender_phone[:3]
                + "*****"
                + sender_phone[-2:]
            )

            print(
                "SDT nguoi gui:",
                hidden_sender_phone
            )

        # Nguoi nhan
        if receiver_phone.strip() == "":
            print("So dien thoai nguoi nhan khong ton tai")

        elif not receiver_phone.isdigit():
            print("So dien thoai nguoi nhan khong hop le")

        elif len(receiver_phone) != 10:
            print(
                "So dien thoai nguoi nhan khong hop le: "
                "So dien thoai phai co dung 10 ky tu"
            )

        else:
            hidden_receiver_phone = (
                receiver_phone[:3]
                + "*****"
                + receiver_phone[-2:]
            )

            print(
                "SDT nguoi nhan:",
                hidden_receiver_phone
            )

    # ==========================
    # CHUC NANG 4
    # ==========================
    elif choice == 4:

        if delivery_note.strip() == "":
            print(
                "Chua co ghi chu giao hang de tim kiem"
            )

        else:

            find_keyword = input(
                "Nhap tu khoa can tim: "
            ).strip()

            replace_keyword = input(
                "Nhap tu khoa thay the: "
            ).strip()

            count_keyword = delivery_note.count(
                find_keyword
            )

            if count_keyword == 0:
                print(
                    "Khong tim thay tu khoa trong ghi chu"
                )

            else:

                new_note = delivery_note.replace(
                    find_keyword,
                    replace_keyword
                )

                print(
                    "\nSo lan xuat hien cua tu khoa:",
                    count_keyword
                )

                print(
                    "Ghi chu sau khi thay the:"
                )

                print(new_note)

    # ==========================
    # CHUC NANG 5
    # ==========================
    elif choice == 5:
        print("Thoat chuong trinh")
        break