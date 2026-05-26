product_description = ""

discount_codes = []

while True:

    print("\n+================================================+")
    print("|      HỆ THỐNG QUẢN LÝ NỘI DUNG SHOPEE          |")
    print("+================================================+")
    print("| 1. Nhập dữ liệu sản phẩm và xem báo cáo        |")
    print("| 2. Chuẩn hóa tên shop                          |")
    print("| 3. Kiểm tra mã giảm giá hợp lệ                 |")
    print("| 4. Tìm kiếm và thay thế từ khóa                |")
    print("| 5. Thoát chương trình                          |")
    print("+================================================+")

    choice = input("Mời bạn chọn chức năng (1-5): ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    if choice == 1:

        print("\n===== NHẬP THÔNG TIN SẢN PHẨM =====")

        shop_name = input("Nhập tên shop: ")

        if not shop_name.strip():
            print("Tên shop không được bỏ trống")
            continue

        product_name = input("Nhập tên sản phẩm: ")

        product_description = input("Nhập mô tả sản phẩm: ")

        if not product_description.strip():
            print("Mô tả sản phẩm không được rỗng")
            continue

        category = input("Nhập danh mục sản phẩm: ")

        keywords = input(
            "Nhập danh sách từ khóa (cách nhau dấu phẩy): "
        )

        cleaned_shop_name = shop_name.strip()

        cleaned_product_name = product_name.strip().title()

        cleaned_description = product_description.strip()

        description_length = len(cleaned_description)

        cleaned_category = " ".join(category.split()).lower()

        keyword_list = [
            keyword.strip()
            for keyword in keywords.split(",")
            if keyword.strip()
        ]

        keyword_count = len(keyword_list)

        print("\n===== BÁO CÁO THỐNG KÊ =====")

        print("Tên shop:", cleaned_shop_name)

        print("Tên sản phẩm:", cleaned_product_name)

        print("Mô tả sản phẩm:", cleaned_description)

        print("Độ dài mô tả:", description_length)

        print("Danh mục:", cleaned_category)

        print("Danh sách từ khóa:", keyword_list)

        print("Số lượng từ khóa:", keyword_count)

        print("Mô tả chữ thường:")
        print(cleaned_description.lower())

        print("Mô tả chữ hoa:")
        print(cleaned_description.upper())

    elif choice == 2:

        print("\n===== CHUẨN HÓA TÊN SHOP =====")

        shop_name = input("Nhập tên shop: ")

        if not shop_name.strip():
            print("Tên shop không được bỏ trống")
            continue

        normalized_name = shop_name.strip()

        normalized_name = normalized_name.lower()

        normalized_name = " ".join(normalized_name.split())

        normalized_name = normalized_name.replace(" ", "-")

        if not normalized_name.startswith("shop-"):
            normalized_name = "shop-" + normalized_name

        print("Tên shop ban đầu:", shop_name)

        print("Tên shop sau chuẩn hóa:", normalized_name)

    elif choice == 3:

        print("\n===== KIỂM TRA MÃ GIẢM GIÁ =====")

        discount_code = input("Nhập mã giảm giá: ")

        if not discount_code:
            print("Mã giảm giá không được rỗng")

        elif " " in discount_code:
            print("Mã giảm giá không được chứa khoảng trắng")

        elif len(discount_code) < 6 or len(discount_code) > 12:
            print("Mã giảm giá phải từ 6 đến 12 ký tự")

        elif discount_code != discount_code.upper():
            print("Mã giảm giá phải viết hoa toàn bộ")

        elif not discount_code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ cái và chữ số")

        elif not discount_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng SALE")

        else:
            print("Mã giảm giá hợp lệ")

            discount_codes.append(discount_code)

            print("Danh sách mã giảm giá hiện tại:")
            print(discount_codes)

    elif choice == 4:

        print("\n===== TÌM KIẾM VÀ THAY THẾ =====")

        if not product_description.strip():
            print("Chưa có mô tả sản phẩm để xử lý")
            continue

        find_keyword = input("Nhập từ khóa cần tìm: ")

        replace_keyword = input("Nhập từ khóa thay thế: ")

        count = product_description.count(find_keyword)

        if count > 0:

            new_description = product_description.replace(
                find_keyword,
                replace_keyword
            )

            print("Số lần xuất hiện của từ khóa:", count)

            print("Mô tả sau khi thay thế:")
            print(new_description)

            product_description = new_description

        else:
            print("Không tìm thấy từ khóa trong mô tả")

    elif choice == 5:

        print("Thoát chương trình")
        break