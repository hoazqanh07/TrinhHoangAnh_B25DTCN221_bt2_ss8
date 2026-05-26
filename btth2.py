shop_name = ""
product_name = ""
product_description = ""
category = ""
keywords = []
discount_codes = []

while True:

    print("""
    +========== HỆ THỐNG QUẢN LÝ SẢN PHẨM ==========+
    |                                               |
    | 1. Nhập dữ liệu sản phẩm và xem báo cáo       |
    | 2. Chuẩn hóa tên shop                         |
    | 3. Kiểm tra mã giảm giá hợp lệ                |
    | 4. Tìm kiếm và thay thế từ khóa               |
    | 5. Thoát chương trình                         |
    |                                               |
    +===============================================+
    """)

    choice = input("Nhập lựa chọn từ 1-5: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ!")
        continue

    match choice:
        case 1:

            shop_name = input("Nhập tên shop: ")
            product_name = input("Nhập tên sản phẩm: ")
            product_description = input("Nhập mô tả sản phẩm: ")
            category = input("Nhập danh mục sản phẩm: ")
            keyword_input = input("Nhập từ khóa (cách nhau bằng dấu phẩy): ")

            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue

            if product_description.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
                continue
 
            shop_name = shop_name.strip()

            product_name = product_name.strip().title()

            product_description = product_description.strip()

            category = category.strip().lower()

            keywords = keyword_input.split(",")
            clean_keywords = []

            for keyword in keywords:
                clean_keywords.append(keyword.strip())

            keywords = clean_keywords
            description_length = len(product_description)

            print("\n===== BÁO CÁO SẢN PHẨM =====")
            print(f"Tên shop: {shop_name}")
            print(f"Tên sản phẩm: {product_name}")
            print(f"Mô tả sản phẩm: {product_description}")
            print(f"Độ dài mô tả: {description_length}")
            print(f"Danh mục: {category}")
            print(f"Từ khóa: {keywords}")
            print(f"Số lượng từ khóa: {len(keywords)}")
            print("\nMô tả chữ thường:")
            print(product_description.lower())
            print("\nMô tả chữ hoa:")
            print(product_description.upper())

        case 2:

            shop = input("Nhập tên shop: ")

            if shop.strip() == "":
                print("Tên shop không được bỏ trống")
                continue
            
            shop = shop.strip().lower()
            shop = shop.replace(" ", "-")

            if not shop.startswith("shop-"):
                shop = "shop-" + shop

            print("\n===== SHOP SAU CHUẨN HÓA =====")

            print(shop)
            
        case 3:

            code = input("Nhập mã giảm giá: ").strip()

            if code == "":
                print("Mã giảm giá không được rỗng")

            elif " " in code:
                print("Mã giảm giá không được chứa khoảng trắng")

            elif len(code) < 6 or len(code) > 12:
                print("Mã giảm giá phải từ 6-12 ký tự")

            elif code != code.upper():
                print("Mã giảm giá phải viết hoa toàn bộ")

            elif not code.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng SALE")

            else:

                valid = True

                i = 0

                while i < len(code):

                    char = code[i]
                    
                    if not char.isalnum():
                        valid = False
                        break

                    i += 1

                if valid:

                    print("Mã giảm giá hợp lệ")

                    discount_codes.append(code)

                    print("Danh sách mã giảm giá:")
                    print(discount_codes)

                else:
                    print("Mã giảm giá chỉ được chứa chữ cái và số")
                    
        case 4:

            if product_description.strip() == "":
                print("Chưa có mô tả sản phẩm!")
                continue

            old_keyword = input("Nhập từ khóa cần tìm: ").strip()
            new_keyword = input("Nhập từ khóa thay thế: ").strip()
            count_keyword = product_description.count(old_keyword)

            if count_keyword > 0:

                updated_description = product_description.replace(
                    old_keyword,
                    new_keyword
                )

                print("\n===== KẾT QUẢ =====")
                print(f"Số lần xuất hiện của từ khóa: {count_keyword}")
                print("Mô tả sau khi thay thế:")
                print(updated_description)

            else:
                print("Không tìm thấy từ khóa")

        case 5:

            print("Thoát chương trình")

            break
        
        
        
'''
input: 
- Tên shop
- Tên sản phẩm
- Mô tả sản phẩm
- Danh mục sản phẩm
- Danh sách từ khóa tìm kiếm
- Lựa chọn menu

output:
- Thông tin sản phẩm sau khi chuẩn hóa
- Độ dài mô tả
- Số lượng từ khóa
- Kết quả kiểm tra mã giảm giá
- Kết quả tìm kiếm và thay thế từ khóa
- Thông báo lỗi nếu dữ liệu không hợp lệ

Giải pháp:
- Sử dụng các phương thức xử lý chuỗi để xử lý các yêu cầu
'''