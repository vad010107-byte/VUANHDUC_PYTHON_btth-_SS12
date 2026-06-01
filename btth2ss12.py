saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },

    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]


while True:

    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ")
    print("4. Tất toán sổ")
    print("5. Tính lãi dự kiến")
    print("6. Kiểm tra rút trước hạn")
    print("7. Thoát")

    try:
        choice = int(input("Nhập lựa chọn: "))

    except:
        print("Lựa chọn không hợp lệ!")
        continue


    # =====================================
    # CASE 1 - XEM DANH SÁCH
    # =====================================
    if choice == 1:

        if len(saving_accounts) == 0:

            print("Danh sách sổ tiết kiệm hiện đang trống")

        else:

            print("\nDanh sách sổ tiết kiệm:")

            count = 1

            for account in saving_accounts:

                print(
                    f"{count}. "
                    f"Mã sổ: {account['account_id']} | "
                    f"Khách hàng: {account['customer_name']} | "
                    f"Số tiền gửi: {account['balance']} | "
                    f"Kỳ hạn: {account['term_months']} tháng | "
                    f"Lãi suất: {account['interest_rate']}%/năm | "
                    f"Trạng thái: {account['status']}"
                )

                count += 1


    # =====================================
    # CASE 2 - MỞ SỔ MỚI
    # =====================================
    elif choice == 2:

        account_id = input(
            "Nhập mã sổ tiết kiệm: "
        ).strip().upper()

        # kiểm tra mã trùng
        duplicate = False

        for account in saving_accounts:

            if account["account_id"] == account_id:
                duplicate = True

        if duplicate == True:

            print("Mã sổ tiết kiệm đã tồn tại!")

        else:

            customer_name = input(
                "Nhập tên khách hàng: "
            ).strip()

            if customer_name == "":

                print(
                    "Tên khách hàng không được để trống"
                )

            else:

                # nhập số tiền gửi
                try:
                    balance = int(
                        input("Nhập số tiền gửi: ")
                    )

                    term_months = int(
                        input("Nhập kỳ hạn gửi: ")
                    )

                    if balance <= 0 or term_months <= 0:

                        print(
                            "Số tiền gửi hoặc kỳ hạn không hợp lệ"
                        )

                    else:

                        # nhập lãi suất
                        try:
                            interest_rate = float(
                                input("Nhập lãi suất năm: ")
                            )

                            if interest_rate <= 0:

                                print(
                                    "Lãi suất không hợp lệ!"
                                )

                            else:

                                new_account = {
                                    "account_id": account_id,
                                    "customer_name": customer_name,
                                    "balance": balance,
                                    "term_months": term_months,
                                    "interest_rate": interest_rate,
                                    "status": "active"
                                }

                                saving_accounts.append(
                                    new_account
                                )

                                print(
                                    "Mở sổ tiết kiệm thành công!"
                                )

                        except:
                            print(
                                "Lãi suất không hợp lệ!"
                            )

                except:
                    print(
                        "Số tiền gửi hoặc kỳ hạn không hợp lệ"
                    )


    # =====================================
    # CASE 3 - CẬP NHẬT
    # =====================================
    elif choice == 3:

        account_id = input(
            "Nhập mã sổ tiết kiệm cần cập nhật: "
        ).strip().upper()

        found = False

        for account in saving_accounts:

            if account["account_id"] == account_id:

                found = True

                if account["status"] == "closed":

                    print(
                        "Không thể cập nhật sổ "
                        "tiết kiệm đã tất toán!"
                    )

                else:

                    customer_name = input(
                        "Nhập tên khách hàng mới: "
                    ).strip()

                    if customer_name == "":

                        print(
                            "Tên khách hàng không được để trống"
                        )

                    else:

                        try:

                            balance = int(
                                input(
                                    "Nhập số tiền gửi mới: "
                                )
                            )

                            term_months = int(
                                input(
                                    "Nhập kỳ hạn mới: "
                                )
                            )

                            if (
                                balance <= 0
                                or term_months <= 0
                            ):

                                print(
                                    "Số tiền gửi hoặc "
                                    "kỳ hạn không hợp lệ"
                                )

                            else:

                                try:

                                    interest_rate = float(
                                        input(
                                            "Nhập lãi suất mới: "
                                        )
                                    )

                                    if interest_rate <= 0:

                                        print(
                                            "Lãi suất không hợp lệ!"
                                        )

                                    else:

                                        account[
                                            "customer_name"
                                        ] = customer_name

                                        account[
                                            "balance"
                                        ] = balance

                                        account[
                                            "term_months"
                                        ] = term_months

                                        account[
                                            "interest_rate"
                                        ] = interest_rate

                                        print(
                                            "Cập nhật thành công!"
                                        )

                                except:
                                    print(
                                        "Lãi suất không hợp lệ!"
                                    )

                        except:
                            print(
                                "Số tiền gửi hoặc "
                                "kỳ hạn không hợp lệ"
                            )

        if found == False:

            print("Không tìm thấy mã sổ tiết kiệm")


    # =====================================
    # CASE 4 - TẤT TOÁN
    # =====================================
    elif choice == 4:

        account_id = input(
            "Nhập mã sổ tiết kiệm cần tất toán: "
        ).strip().upper()

        found = False

        for account in saving_accounts:

            if account["account_id"] == account_id:

                found = True

                account["status"] = "closed"

                print("Tất toán thành công!")

        if found == False:

            print("Không tìm thấy mã sổ tiết kiệm")


    # =====================================
    # CASE 5 - TÍNH LÃI
    # =====================================
    elif choice == 5:

        account_id = input(
            "Nhập mã sổ tiết kiệm cần tính lãi: "
        ).strip().upper()

        found = False

        for account in saving_accounts:

            if account["account_id"] == account_id:

                found = True

                if account["status"] == "closed":

                    print(
                        "Không thể thao tác với "
                        "sổ tiết kiệm đã tất toán"
                    )

                else:

                    interest = (
                        account["balance"]
                        * account["interest_rate"]
                        / 100
                        * account["term_months"]
                        / 12
                    )

                    total_money = (
                        account["balance"]
                        + interest
                    )

                    print("\n===== KẾT QUẢ =====")

                    print(
                        "Tiền lãi dự kiến:",
                        interest
                    )

                    print(
                        "Tổng tiền nhận:",
                        total_money
                    )

        if found == False:

            print("Không tìm thấy mã sổ tiết kiệm")


    # =====================================
    # CASE 6 - RÚT TRƯỚC HẠN
    # =====================================
    elif choice == 6:
        account_id = input(
            "Nhập mã sổ tiết kiệm cần kiểm tra: "
        ).strip().upper()

        found = False

        for account in saving_accounts:

            if account["account_id"] == account_id:

                found = True

                # kiểm tra trạng thái
                if account["status"] == "closed":
                    print(
                        "Không thể thao tác với "
                        "sổ tiết kiệm đã tất toán"
                    )

                else:

                    actual_months = input(
                        "Nhập số tháng thực gửi: "
                    )

                    # kiểm tra có phải số hay không
                    if actual_months.isdigit() == False:

                        print(
                            "Số tháng thực gửi "
                            "không hợp lệ!"
                        )

                    else:

                        actual_months = int(actual_months)

                        # kiểm tra > 0
                        if actual_months <= 0:

                            print(
                                "Số tháng thực gửi "
                                "không hợp lệ!"
                            )

                        else:

                            # rút trước hạn
                            if (
                                actual_months
                                < account["term_months"]
                            ):

                                print("\nRút trước hạn!")

                                applied_rate = 0.5

                            else:

                                print(
                                    "\nĐủ điều kiện "
                                    "hưởng lãi đúng hạn!"
                                )

                                applied_rate = account[
                                    "interest_rate"
                                ]


                            # tính lãi
                            interest = (
                                account["balance"]
                                * applied_rate
                                / 100
                                * actual_months
                                / 12
                            )

                            # tổng tiền
                            total_money = (
                                account["balance"]
                                + interest
                            )

                            print(
                                "Lãi suất áp dụng:",
                                applied_rate
                            )

                            print(
                                "Tiền lãi nhận được:",
                                interest
                            )

                            print(
                                "Tổng tiền nhận:",
                                total_money
                            )

        if found == False:

            print("Không tìm thấy mã sổ tiết kiệm")
        # =====================================
        # CASE 7 - THOÁT
        # =====================================
        elif choice == 7:

            print("Thoát chương trình!")
            break


        else:

            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập lại"
            )