product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    check_decision = input("===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====\n"
                           "1. Hiển thị danh sách sản phẩm\n"
                           "2. Bán sản phẩm cho khách hàng\n"
                           "3. Xử lý đổi trả sản phẩm\n"
                           "4. Áp dụng giảm giá cho sản phẩm\n"
                           "5. Nhập thêm hàng vào kho cửa hàng\n"
                           "6. Thoát chương trình\n"
                           "Lựa chọn(1-6): "
                           )
    if check_decision.isalpha():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    else:
        decision = int(check_decision)
        match decision:
            case 1:
                if len(product_list) <= 0:
                    print("Danh sách sản phẩm hiện đang trống")
                else:
                    print("Danh sách sản phẩm hiện tại:")
                    for i in product_list:
                        if i["quantity"] <= 0:
                            status = "Hết hàng"
                        elif i["quantity"] <=5:
                            status = "Sắp hết hàng"
                        elif i["quantity"] > 5:
                            status = "Còn hàng"
                        print(f"{product_list.index(i) + 1}.  Mã SP: {i["product_id"]} | Tên: {i["product_name"]} |  Giá: {i["price"]}  | Tồn kho: {i["quantity"]} | Đã bán: {i["sold"]} | Đổi trả: {i["returned"]} |  Giảm giá: {i["discount"]} % | Trạng thái: {status}")
            case 2:
                found =False
                while True:
                    sell_id = input("Nhập mã sản phẩm khách muốn mua:   ").strip().upper()
                    for i in product_list:
                        if sell_id == i["product_id"]:
                            found = True
                            while True:
                                sell_quant = int(input("Nhập số lượng khách mua:    "))
                                if sell_quant <0:
                                    print("Số lượng bán cần phải không âm")
                                elif sell_quant > i["quantity"]:
                                    print("Không đủ số lượng tồn kho để bán")
                                else:
                                    i["quantity"]-=sell_quant
                                    i["sold"]+=sell_quant
                                    after_discount = i["price"] * (100 - i["discount"])/100
                                    total_paid = after_discount * sell_quant
                                    print(f"Tổng tiền: {total_paid:,} VND")
                                    break
                    if not found:
                        print("Mã sản phẩm không tồn tại")
                    else:
                        print("Đã bán thành công")
                        break           
            case 3:
                found = False
                while True:
                    return_id = input("Nhập mã sản phẩm khách muốn đổi/trả: ").strip().upper()
                    for i in product_list:
                        if return_id == i["product_id"]:
                            found =True
                            while True:
                                return_quant = int(input("Nhập số lượng đổi/trả: "))
                                if return_quant <0:
                                    print("Số lượng đổi trả không được là số âm")
                                elif return_quant > i["sold"]:
                                    print("Số lượng đổi trả không được quá số lượng bán")
                                else:
                                    i["sold"]-=return_quant
                                    i["quantity"]+=return_quant
                                    i["returned"]+=return_quant
                                    after_discount = i["price"]*(100-i["discount"])/100
                                    total_repaid = after_discount * return_quant
                                    print(f"Tổng tiền cần trả lại cho khách: {total_repaid:,} VND")
                                    break
                    if not found:
                        print("Mã sản phẩm không tồn tại")
                    else:
                        print("Hoàn trả sản phẩm thành công")
                        break
            case 4:
                found = False
                while True:
                    discount_id = input("Nhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()
                    for i in product_list:
                        if discount_id == i["product_id"]:
                            found =True
                            while True:
                                discount_percentage = int(input("Nhập phần trăm giảm giá: "))
                                if discount_percentage < 0 or discount_percentage > 70:
                                    print("Phần trăm giảm giá phải là số nguyên từ 0 đến 70")
                                else:
                                    i["discount"] = discount_percentage
                                    print("Đã cập nhật phần trăm giảm giá thành công")
                                    break
                    if not found:
                        print("Mã sản phẩm không tồn tại")
                    else:
                        break
            case 5:
                found = False
                while True:
                    add_id = input("Nhập mã sản phẩm cần nhập thêm:  ").strip().upper()
                    for i in product_list:
                        if add_id == i["product_id"]:
                            found = True
                            while True:
                                add_quant = int(input("Nhập số lượng nhập thêm: "))
                                if add_quant <0:
                                    print("Số lượng thêm vào không được là số âm")
                                else:
                                    i["quantity"]+=add_quant
                                    print("Đã bổ sung thành công số lượng sản phẩm")
                                    break
                    if not found:
                        print("Mã sản phẩm không tồn tại")
                    else:
                        break
            case 6:
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

'''
Cách giải quyết những vấn đề được đưa ra:
Bẫy 1 — Người dùng nhập mã sản phẩm bị thừa khoảng trắng hoặc viết thường
    Sử dụng strip kèm theo upper ngay sau biến nhập để có thể xóa khoảng trắng thừa và tránh việc viết thường của người dùng
Bẫy 2 — Bán sản phẩm không tồn tại
    sử dụng vòng lặp for kêtys hợp với if-else để so sánh mã sản phẩm người dùng nhập vào với giá trị của key mã sản phẩm. Nếu như nhau, 
    thì tiếp tục cho bán sản phẩm. Nếu không, thông báo mã sản phẩm không tồn tại
Bẫy 3 — Bán vượt quá tồn kho
    sử dụng if-else và vòng lặp for để kiểm tra giá trị của key chứa số lượng tồn kho tại vị trí i có giá trị nhỏ hơn số lượng người dùng nhập vào cho việc bán đi 
    không. Nếu có, thông báo rằng số lượng tồn kho không đủ cho việc mua, nếu không, tiến hành bán đi
Bẫy 4 — Đổi trả sản phẩm không tồn tại
    sử dụng vòng lặp for kêtys hợp với if-else để so sánh mã sản phẩm người dùng nhập vào với giá trị của key mã sản phẩm. Nếu như nhau, 
    thì tiếp tục cho đổi trả sản phẩm. Nếu không, thông báo mã sản phẩm không tồn tại
Bẫy 5 — Số lượng đổi/trả vượt quá số lượng đã bán
    sử dụng if-else và vòng lặp for để kiểm tra giá trị của key chứa số lượng đã bán tại vị trí i có giá trị nhỏ hơn số lượng người dùng nhập vào cho việc đổi trả 
    không. Nếu có, thông báo rằng số lượng đã bán không đủ hợp lý cho việc đổi trả, nếu không, tiến hành đổi trả
Bẫy 6 — Phần trăm giảm giá không hợp lệ
    sử dụng if-else để kiểm tra giá trị giảm giá mà người dùng nhaapj vào có phải số nguyên nằm trong khoảng từ 0-70 không? Nếu không, thông báo không hợp lệ và 
    yêu cầu nhập lại. Nếu đã hợp lệ, cập nhật lại giá trị cho key giảm giá tại vị trí tìm thấy mã hàng
Bẫy 7 — Nhập sai lựa chọn menu
sử dụng if-else kết hợp với isalpha để kiểm tra chữ cái. Nếu không phải gán lại kiểu giá trị về int cho biến chọn menu, sử dụng match case
    để kiểm tra những trường hợp không có còn lại 
'''