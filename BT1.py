# 1. Phân tích Input / Output
# Dữ liệu đầu vào (Input):

# Danh sách cart_items ban đầu chứa các dictionary con mô tả sản phẩm trong giỏ hàng (gồm các key: "id", "name", "number", "price").

# Lựa chọn từ menu của người dùng (Chuỗi kí tự từ "1" đến "5" hoặc bất kỳ dữ liệu lỗi nào).

# Thông tin nhập từ bàn phím khi Thêm/Sửa/Xóa sản phẩm (Mã sản phẩm, Tên sản phẩm, Số lượng, Đơn giá).

# Dữ liệu đầu ra (Output):

# Giao diện Menu CLI tương tác trực quan.

# Danh sách sản phẩm được định dạng dạng bảng kèm theo việc tính toán hiển thị Tổng số lượng và Tổng tiền của toàn bộ giỏ hàng.

# Các thông báo phản hồi nghiệp vụ (Thành công, Thất bại, Báo lỗi dữ liệu đầu vào khi dính bẫy).

# 💡 2. Đề xuất giải pháp & Xử lý Edge Cases
# Chuẩn hóa dữ liệu: Sử dụng phương thức .strip() để xóa khoảng trắng thừa ở hai đầu và .upper() để viết hoa mã sản phẩm (giúp việc tìm kiếm chính xác, không phân biệt chữ hoa/chữ thường).

# Xử lý Bẫy 1 (Số lượng hoặc Đơn giá âm): Trước khi thực hiện Thêm (Chức năng 2) hoặc Cập nhật (Chức năng 3), hệ thống phải kiểm tra xem giá trị số lượng nhập vào phải > 0 và đơn giá phải >= 0. Để chương trình không bị lỗi crash giữa chừng, ta dùng .isdigit() để kiểm tra chuỗi nhập vào có phải là số hay không trước khi ép kiểu int. Nếu không hợp lệ, thông báo lỗi và hủy thao tác.

# Xử lý Bẫy 2 (Cập nhật/Xóa sản phẩm không tồn tại): Khi thực hiện Chức năng 3 hoặc Chức năng 4, duyệt qua danh sách giỏ hàng. Nếu không tìm thấy mã sản phẩm trùng khớp, hiển thị thông báo chính xác: "Mã sản phẩm không tồn tại trong giỏ hàng.".

# Xử lý Bẫy 3 (Menu Validation): Sử dụng cấu trúc rẽ nhánh if-elif-else kết hợp vòng lặp while True. Nếu người dùng nhập lựa chọn nằm ngoài khoảng "1" đến "5" hoặc nhập chữ, hệ thống sẽ in thông báo cảnh báo và quay lại hiển thị menu ban đầu.

# 📋 3. Thiết kế thuật toán (Pseudocode)
# Plaintext
# BẮT ĐẦU VÒNG LẶP VÔ HẠN (while True)
#     In Menu hệ thống quản lý giỏ hàng Amazon (1-5)
#     Nhập lua_chon từ người dùng
    
#     NẾU lua_chon == "1":
#         In tiêu đề bảng (STT | Mã SP | Tên Sản Phẩm | SL | Đơn Giá | Thành Tiền)
#         Khởi tạo tong_so_luong = 0, tong_tien = 0
#         Duyệt qua từng sản phẩm trong cart_items:
#             thanh_tien = number * price
#             tong_so_luong += number
#             tong_tien += thanh_tien
#             In thông tin sản phẩm định dạng theo hàng
#         In tong_so_luong và tong_tien
        
#     NẾU lua_chon == "2":
#         Nhập id_sp, name_sp, number_sp, price_sp
#         Chuẩn hóa id_sp = id_sp.strip().upper()
#         Kiểm tra nếu không phải số hoặc number_sp <= 0 hoặc price_sp < 0:
#             In "Lỗi: Số lượng phải > 0 và đơn giá phải >= 0" -> Quay lại menu
#         Tìm kiếm id_sp trong cart_items:
#             Nếu tìm thấy -> Cộng dồn: sản phẩm["number"] += number_sp
#             Nếu không tìm thấy -> Thêm dict mới vào cuối danh sách cart_items
#         In "Thêm/Cập nhật sản phẩm vào giỏ hàng thành công!"
        
#     NẾU lua_chon == "3":
#         Nhập id_sp, number_new
#         Chuẩn hóa id_sp
#         Kiểm tra nếu number_new <= 0 hoặc không phải số:
#             In "Lỗi: Số lượng cập nhật phải > 0" -> Quay lại menu
#         Tìm kiếm id_sp trong cart_items:
#             Nếu tìm thấy -> Cập nhật sản phẩm["number"] = number_new
#             Nếu không tìm thấy -> In "Mã sản phẩm không tồn tại trong giỏ hàng."
            
#     NẾU lua_chon == "4":
#         Nhập id_sp cần xóa -> Chuẩn hóa
#         Tìm kiếm id_sp trong cart_items:
#             Nếu tìm thấy -> Xóa sản phẩm khỏi danh sách
#             Nếu không tìm thấy -> In "Mã sản phẩm không tồn tại trong giỏ hàng."
            
#     NẾU lua_chon == "5":
#         In "Thoát chương trình." -> Dừng vòng lặp (break)
        
#     NGƯỢC LẠI (Bẫy 3):
#         In "Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1-5!"
# KẾT THÚC VÒNG LẶP
# (2) Triển khai Source Code Python hoàn chỉnh
# Dưới đây là toàn bộ mã nguồn được xây dựng chuẩn mực theo phong cách snake_case, giải quyết triệt để các yêu cầu và bẫy dữ liệu của đề bài:

# Python
# # Dữ liệu mẫu ban đầu của giỏ hàng
# cart_items = [
#     {
#         "id": "P001", 
#         "name": "Dien thoai iPhone 15",
#         "number": 1,
#         "price": 25000000
#     },
#     {
#         "id": "P002",
#         "name": "Op lung Silicon", 
#         "number": 2, 
#         "price": 150000
#     }
# ]

# # Vòng lặp chính điều khiển chương trình CLI
# while True:
#     print("\n" + "="*20 + " AMAZON CART MANAGEMENT CLI " + "="*20)
#     print("1. Xem chi tiết giỏ hàng và Tổng tiền")
#     print("2. Thêm sản phẩm mới hoặc Tăng số lượng")
#     print("3. Cập nhật số lượng sản phẩm")
#     print("4. Xóa sản phẩm khỏi giỏ hàng")
#     print("5. Thoát chương trình")
#     print("="*68)
    
#     choice = input("Mời bạn chọn chức năng (1-5): ").strip()
    
#     # --- CHỨC NĂNG 1: XEM CHI TIẾT GIỎ HÀNG ---
#     if choice == "1":
#         print("\n--- CHI TIẾT GIỎ HÀNG ---")
#         if not cart_items:
#             print("Giỏ hàng của bạn đang trống.")
#         else:
#             # In tiêu đề bảng định dạng thô thoáng đẹp
#             print(f"{'STT':<5} | {'Mã SP':<8} | {'Tên Sản Phẩm':<25} | {'SL':<5} | {'Đơn Giá (đ)':<15} | {'Thành Tiền (đ)'}")
#             print("-" * 85)
            
#             total_quantity = 0
#             total_amount = 0
            
#             for index, item in enumerate(cart_items, start=1):
#                 item_total = item["number"] * item["price"]
#                 total_quantity += item["number"]
#                 total_amount += item_total
                
#                 print(f"{index:<5} | {item['id']:<8} | {item['name']:<25} | {item['number']:<5} | {item['price']:<15,} | {item_total:,}")
            
#             print("-" * 85)
#             print(f" => Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
#             print(f" => TỔNG TIỀN THANH TOÁN: {total_amount:,} đ")
            
#     # --- CHỨC NĂNG 2: THÊM SẢN PHẨM MỚI HOẶC TĂNG SỐ LƯỢNG ---
#     elif choice == "2":
#         print("\n--- THÊM/TĂNG SỐ LƯỢNG SẢN PHẨM ---")
#         product_id = input("Nhập mã sản phẩm: ").strip().upper()
#         product_name = input("Nhập tên sản phẩm: ").strip()
#         num_input = input("Nhập số lượng: ").strip()
#         price_input = input("Nhập đơn giá: ").strip()
        
#         # Bẫy 1: Kiểm tra tính hợp lệ của số lượng và đơn giá (Đảm bảo là số và không âm)
#         if not (num_input.isdigit() and price_input.isdigit()):
#             print("Lỗi: Số lượng và đơn giá phải là ký tự số hợp lệ!")
#             continue
            
#         product_number = int(num_input)
#         product_price = int(price_input)
        
#         if product_number <= 0 or product_price < 0:
#             print("Lỗi: Số lượng phải lớn hơn 0 và đơn giá không được âm!")
#             continue
            
#         # Kiểm tra xem mã sản phẩm đã tồn tại trong giỏ hàng chưa
#         found_item = None
#         for item in cart_items:
#             if item["id"] == product_id:
#                 found_item = item
#                 break
                
#         if found_item:
#             # Nếu đã tồn tại, cộng dồn số lượng mới nhập vào số lượng cũ
#             found_item["number"] += product_number
#             print(f"Mã sản phẩm {product_id} đã tồn tại. Đã cộng dồn số lượng thành công!")
#         else:
#             # Nếu chưa tồn tại, tạo dictionary mới và append vào list
#             new_item = {
#                 "id": product_id,
#                 "name": product_name,
#                 "number": product_number,
#                 "price": product_price
#             }
#             cart_items.append(new_item)
#             print("Thêm sản phẩm mới vào giỏ hàng thành công!")
            
#     # --- CHỨC NĂNG 3: CẬP NHẬT SỐ LƯỢNG SẢN PHẨM ---
#     elif choice == "3":
#         print("\n--- CẬP NHẬT SỐ LƯỢNG SẢN PHẨM ---")
#         product_id = input("Nhập mã sản phẩm cần sửa số lượng: ").strip().upper()
        
#         # Kiểm tra sự tồn tại của sản phẩm trước khi đòi nhập số lượng (Tối ưu trải nghiệm)
#         found_item = None
#         for item in cart_items:
#             if item["id"] == product_id:
#                 found_item = item
#                 break
                
#         # Bẫy 2: Nếu nhập mã sản phẩm không có trong giỏ
#         if not found_item:
#             print("Mã sản phẩm không tồn tại trong giỏ hàng.")
#             continue
            
#         num_input = input("Nhập số lượng mới: ").strip()
        
#         # Bẫy 1: Kiểm tra số lượng mới nhập hợp lệ
#         if not num_input.isdigit():
#             print("Lỗi: Số lượng phải là số nguyên!")
#             continue
            
#         new_number = int(num_input)
#         if new_number <= 0:
#             print("Lỗi: Số lượng phải lớn hơn 0!")
#             continue
            
#         # Tiến hành cập nhật
#         found_item["number"] = new_number
#         print(f"Cập nhật số lượng cho sản phẩm {product_id} thành công!")
        
#     # --- CHỨC NĂNG 4: XÓA SẢN PHẨM KHỎI GIỎ HÀNG ---
#     elif choice == "4":
#         print("\n--- XÓA SẢN PHẨM KHỎI GIỎ HÀNG ---")
#         product_id = input("Nhập mã sản phẩm muốn xóa: ").strip().upper()
        
#         # Tìm kiếm vị trí sản phẩm
#         found_index = -1
#         for index, item in enumerate(cart_items):
#             if item["id"] == product_id:
#                 found_index = index
#                 break
                
#         # Bẫy 2: Nếu nhập mã sản phẩm không có trong giỏ để xóa
#         if found_index == -1:
#             print("Mã sản phẩm không tồn tại trong giỏ hàng.")
#         else:
#             # Xóa hoàn toàn sản phẩm khỏi danh sách bằng phương thức pop()
#             removed_item = cart_items.pop(found_index)
#             print(f"Đã xóa hoàn toàn sản phẩm '{removed_item['name']}' ({product_id}) khỏi giỏ hàng!")
            
#     # --- CHỨC NĂNG 5: THOÁT CHƯƠNG TRÌNH ---
#     elif choice == "5":
#         print("\nCảm ơn bạn đã sử dụng Amazon Cart Management CLI. Tạm biệt!")
#         break
        
#     # --- BẪY 3: MENU VALIDATION (Nhập sai lựa chọn menu) ---
#     else:
#         print("Lựa chọn không hợp lệ! Vui l