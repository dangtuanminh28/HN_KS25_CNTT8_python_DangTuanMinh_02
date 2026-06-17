category_list = [
    {
        'id': 'SP001',
        'name': 'Chuot khong day Logitech',
        'price': 250000,
        'stock': 15,
        'safe_stock': 20,
        'total': 3750000,
        'status': 'Cảnh báo'
    }
]

def show_category(category_list) :
    if category_list == [] :
        print("Kho hàng hiện trống!")
        return
    else :
        print("THÔNG TIN KHO HÀNG")
        for cats in category_list :
            print(f"Mã SP: {cats['id']} | Tên sản phẩm: {cats['name']} | Đơn giá vốn: {cats['price']} | "
                  f"Số lượng tồn: {cats['stock']} | Định mức tối thiếu: {cats['safe_stock']} | Tổng giá trị tồn: {cats['total']} | "
                  f"Trạng thái tồn kho: {cats['status']}")

def add_category(category_list) :
    check_id = input("Nhập mã sản phẩm để thêm: ").strip().upper()
    if check_id == '' :
        print("Mã sản phẩm không được để trống!")
        return
    for cats in category_list :
        if check_id == cats['id'] :
            print("Mã sản phẩm đã tồn tại!")
            return
        else :
            add_name = input("Nhập tên sản phẩm để thêm: ").strip().upper()
            if add_name == '' :
                print("Tên sản phẩm không được để trống!")
                return
            else :
                add_price_str = input("Nhập giá sản phẩm để thêm: ").strip()
                add_price = int(add_price_str)
                if add_price_str == '' :
                    print("Giá sản phẩm không được để trống!")
                    return

                if add_price <= 0 or not add_price_str.isdigit():
                    print("Giá không hợp lệ!")
                    return
                else :
                    add_stock_str = input("Nhập số lượng tồn để thêm: ").strip()
                    add_stock = int(add_stock_str)
                    if add_stock_str == '' :
                        print("Số lượng không được để trống!")
                        return
                    if add_price <= 0 or not add_price_str.isdigit():
                        print("Số lượng không hợp lệ!")
                        return
                    else :
                        add_safe_stock_str = input("Nhập định mức tồn để thêm: ").strip()
                        add_safe_stock = int(add_safe_stock_str)
                        if add_safe_stock_str == '' :
                            print("Định mức không được để trống!")
                            return
                        if add_price <= 0 or not add_price_str.isdigit():
                            print("Định mức không hợp lệ!")
                            return
    else :
        total = add_price * add_stock
        if add_stock == 0:
            status = 'Hết hàng'
        elif add_stock < add_safe_stock:
            status = 'Cảnh báo'
        elif add_stock == add_safe_stock:
            status = 'An toàn'
        elif add_stock > add_safe_stock:
            status = 'Quá tải'

        new_category = {
            'id': check_id,
            'name': add_name,
            'price': add_price,
            'stock': add_stock,
            'safe_stock': add_safe_stock,
            'total': total,
            'status': status
        }
        category_list.append(new_category)
        print("Thêm thành công")
        return
    
def del_category(category_list) :
    check_id = input("Nhập mã sản phẩm để xóa: ").strip().upper()
    if check_id == '':
        print("Mã sản phẩm không được để trống!")
    for cats in category_list :
        if check_id == cats['id'] :
            print("Xóa thành công!")
            return
    else :
        print("Mã không tồn tại!")
        return

def update_category(category_list) :
    check_id = input("Nhập mã sản phẩm để cập nhật: ").strip().upper()
    if check_id == '':
        print("Mã sản phẩm không được để trống!")
    for cats in category_list :
        if check_id == cats['id'] :
            add_price_str = input("Nhập giá sản phẩm mới: ").strip()
            add_price = int(add_price_str)
            
            if add_price <= 0 or not add_price_str.isdigit():
                print("Giá không hợp lệ!")
                return
            if add_price_str == '' :
                print("Giá sản phẩm không được để trống!")
                return
            else :
                add_stock_str = input("Nhập số lượng tồn mới: ").strip()
                add_stock = int(add_stock_str)
                if add_stock_str == '' :
                    print("Số lượng không được để trống!")
                    return
                if add_stock < 0 or not add_stock_str.isdigit():
                    print("Số lượng không hợp lệ!")
                    return
                else :
                    add_safe_stock_str = input("Nhập số định mức tồn mới: ").strip()
                    add_safe_stock = int(add_safe_stock_str)
                    if add_safe_stock_str == '' :
                        print("Định mức không được để trống!")
                        return
                    if add_stock <= 0 or not add_stock_str.isdigit():
                        print("Định mức không hợp lệ!")
                        return
                    else :
                        total = add_price * add_stock
                        if add_stock == 0:
                            status = 'Hết hàng'
                        elif add_stock < add_safe_stock:
                            status = 'Cảnh báo'
                        elif add_stock == add_safe_stock:
                            status = 'An toàn'
                        elif add_stock > add_safe_stock:
                            status = 'Quá tải'
                        cats['price'] = add_price,
                        cats['stock'] = add_stock,
                        cats['safe_stock'] = add_safe_stock
                        cats['total'] = total
                        cats['status'] = status
                        
                        print("Cập nhật thành công")
                        return
    else :
        print("Mã không tồn tại!")
        return    
def total_category(category_list) :
    if category_list == [] :
        print("Kho hàng hiện trống!")
        return
    else :
        print("THÔNG TIN KHO HÀNG")
        for cats in category_list :
            print(f"Mã SP: {cats['id']} | Tên sản phẩm: {cats['name']} | Trạng thái tồn kho: {cats['status']}")
while True :
    print("""
--- KHO QUẢN LÝ DANH MỤC SẢN PHẨM ---
1. Hiển thị danh sách kho hàng
2. Khai báo sản phẩm mới
3. Cập nhật số lượng và giá vốn
4. Xóa sản phẩm khỏi danh mục
5. Tìm kiếm sản phẩm
6. Thống kê trạng thái kho hàng
7. Thoát chương trình
""")
    choice = input("Nhập chương trình(1-7): ")
    if choice == '1' :
        show_category(category_list)
    elif choice == '2' :
        add_category(category_list)
    elif choice == '3' :
        update_category(category_list)
    elif choice == '4' :
        del_category(category_list)
    elif choice == '6' :
        total_category(category_list)
    elif choice == '7':
        print("Thoát chương trình")
        break
    else :
        print("Vui lòng nhập lại (1-7)!")