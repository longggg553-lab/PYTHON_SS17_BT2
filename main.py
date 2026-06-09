import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def display_labels():
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = (
        "Mã: {code:<10} | "
        "Tên: {name:<20} | "
        "Giá: {price} VND | "
        "Rating: {rating}*"
    )

    for product in product_list:
        try:
            code, name, price, rating = product.split("-")

            data = {
                "code": code,
                "name": name,
                "price": f"{int(price):,}",
                "rating": rating
            }

            print(template.format_map(data))

        except (ValueError, IndexError):
            product_code = product.split("-")[0]
            print(
                f"Bỏ qua sản phẩm {product_code} "
                f"do sai cấu trúc dữ liệu"
            )

def get_sort_key(product):
    try:
        code, name, price, rating = product.split("-")

        if not price.isdigit():
            raise ValueError

        return (-float(rating), int(price))

    except (ValueError, IndexError):
        return (float("inf"), float("inf"))

def sort_products():
    product_list.sort(key=get_sort_key)

    print("\n--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for index, product in enumerate(product_list, start=1):
        print(f"{index}. {product}")

def calculate_total_inventory():
    valid_prices = []

    for product in product_list:
        try:
            parts = product.split("-")

            if len(parts) < 4:
                raise IndexError

            price = parts[2]

            if not price.isdigit():
                raise ValueError

            valid_prices.append(int(price))

        except (ValueError, IndexError):
            product_code = product.split("-")[0]

            print(
                f"Bỏ qua sản phẩm {product_code} "
                f"do sai cấu trúc dữ liệu"
            )

    total = functools.reduce(
        lambda acc, value: acc + value,
        valid_prices,
        0
    )

    return total

def display_total_inventory():
    print("\n--- TỔNG GIÁ TRỊ KHO ---")

    total = calculate_total_inventory()

    print(
        f"Tổng giá trị các mặt hàng hiện tại là: "
        f"{total:,} VND."
    )

while True:
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
    print("2. Sắp xếp sản phẩm thông minh (sort key)")
    print("3. Tính tổng giá trị kho hàng (reduce)")
    print("4. Đóng hệ thống")
    print("================================================")

    choice = input("Chọn chức năng (1-4): ").strip()

    if choice == "1":
        display_labels()
    elif choice == "2":
        sort_products()
    elif choice == "3":
        display_total_inventory()
    elif choice == "4":
        print("Đóng hệ thống thành công!")
        break
    else:
        print("Lựa chọn không hợp lệ!")