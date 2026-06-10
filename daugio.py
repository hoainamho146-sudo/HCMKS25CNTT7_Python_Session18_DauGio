products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]

def show_products(products_list):
    if not products_list:
        print("Cửa hàng hiện chưa có sản phẩm nào!")
        return

    print(f"{'ID':<10} | {'Tên sản phẩm':<25} | {'Giá bán':>12}")
    print("-" * 53)
    for products in products_list:
        formatted_price = f"{products['price']:,} VNĐ"
        print(f"{products['id']:<10} | {products['name']:<25} | {formatted_price:>12}")

def add_product(products_list):
    print("--- THÊM MỚI SẢN PHẨM ---")
    while True:
        id_input = input("Nhập ID sản phẩm: ").strip()
        if not id_input:
            print("ID sản phẩm không được để trống. Vui lòng nhập lại!")
            continue
        if any(products['id'].lower() == id_input.lower() for products in products_list):
            print("ID sản phẩm đã tồn tại. Vui lòng nhập ID khác!")
            continue
        break

    while True:
        name_input = input("Nhập tên sản phẩm: ").strip()
        if not name_input:
            print("Tên sản phẩm không được để trống. Vui lòng nhập lại!")
            continue
        break

    while True:
        try:
            price_input = int(input("Nhập giá bán sản phẩm: "))
            if price_input <= 0:
                print("=> Lỗi: Giá bán phải là số nguyên lớn hơn 0. Vui lòng nhập lại!")
                continue
            break
        except ValueError:
            print("Giá bán phải là một số nguyên hợp lệ. Vui lòng nhập lại!")

    new_product = {'id': id_input, 'name': name_input, 'price': price_input}
    products_list.append(new_product)
    print("Thêm sản phẩm thành công!")

def update_price(products_list):
    print("--- CẬP NHẬT GIÁ SẢN PHẨM ---")
    search_id = input("Nhập ID sản phẩm cần thay đổi giá: ").strip()
    
    found_product = None
    for products in products_list:
        if products['id'].lower() == search_id.lower():
            found_product = products
            break
            
    if found_product:
        while True:
            try:
                new_price = int(input(f"Nhập giá mới cho sản phẩm [{found_product['name']}]: "))
                if new_price <= 0:
                    print("Giá bán phải là số nguyên lớn hơn 0. Vui lòng nhập lại!")
                    continue
                break
            except ValueError:
                print("Giá bán phải là một số nguyên hợp lệ. Vui lòng nhập lại!")
        
        found_product['price'] = new_price
        print("Cập nhật giá thành công!")
    else:
        print(f"Không tìm thấy sản phẩm có mã [{search_id}]!")

def main():
    while True:
        choice = input(""" 
==================================
QUẢN LÝ CỬA HÀNG - MINI STORE
==================================
1. Xem danh sách sản phẩm hiện có
2. Thêm mới một sản phẩm
3. Cập nhật giá sản phẩm theo ID
4. Thoát chương trình
==================================
Nhập chức năng(1-4): """)
        if not choice.isdigit():
            print("Lựa chọn không hợp lệ! Vui lòng nhập 1-4")
            continue
        choice = int(choice)
        match choice:
            case 1:
                show_products(products)
            case 2:
                add_product(products)
            case 3:
                update_price(products)
            case 4:
                print("Cảm ơn bạn đã sử dụng phần mềm!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 4.")
main()
