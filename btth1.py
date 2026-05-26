# Khai báo các biến chứa thông tin
username = ""
title = ""
desc = ""
tags = ""

# biến kiểm tra điều kiện
done = False

while True:
    print("+============================================+")
    print("|      HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK      |")
    print("+============================================+")
    print("|1. Nhập và phân tích thông tin video        |")
    print("|2. Chuẩn hóa tên tài khoản                  |")
    print("|3. Kiểm tra tính hợp lệ của hashtag         |")
    print("|4. Kiểm tra và thay thế từ khóa trong mô tả |")
    print("|5. Thoát chương trình                       |")
    print("+============================================+")
    
    option = input("> Mời bạn chọn chức năng (1-5): ").strip()
    
    match option:
        case "1":
            print("")
            print("+============================================+")
            print("|     NHẬP VÀ PHÂN TÍCH THÔNG TIN VIDEO      |")
            print("+============================================+")
            
            u_input = input("Nhập tên tài khoản đăng nhập: ") # __input là từ người dùng nhập
            if u_input.strip() == "":
                print("\nDỮ LIỆU KHÔNG HỢP LỆ!!!")
                print("Tên tài khoản không được rỗng!!!\n")
                continue
                
            t_input = input("Tiêu đề của video: ")
            
            d_input = input("Nhập mô tả video: ")
            if d_input.strip() == "":
                print("\nDỮ LIỆU KHÔNG HỢP LỆ!!!")
                print("Mô tả video không được rỗng!!!\n")
                continue
                
            tags_input = input("Nhập danh sách hashtag: ")
            
            # Lưu vào các biến chính của hệ thống
            username = u_input
            title = t_input
            desc = d_input
            done = True
            
            # Xử lý chuẩn hóa chuỗi hashtag
            # Loại bỏ khoảng trắng thừa ở hai đầu chuỗi nhập vào
            tags = tags_input.strip()
            
            # Tính số lượng hashtag dựa trên số dấu phẩy không dùng list
            total_tags = 0
            if tags != "":
                # Đếm số dấu thăng
                total_tags = tags.count("#")
            
            # Tính số lượng từ trong mô tả (Dùng phương thức count khoảng trắng + 1)
            clean_desc = desc.strip()
            total_desc = 0
            if clean_desc != "":
                total_desc = clean_desc.count(" ") + 1
            
            # --- In báo cáo thống kê ---
            print("\n Hoàn tất thêm thông tin! BÁO CÁO THỐNG KÊ:")
            print(f"- Tên tài khoản (bỏ khoảng trắng): {username.strip()}")
            print(f"- Tiêu đề (viết hoa chữ cái đầu): {title.strip().title()}")
            print(f"- Mô tả video: {clean_desc}")
            print(f"  + Độ dài mô tả: {len(clean_desc)} ký tự")
            print(f"  + Số lượng từ: {total_desc} từ")
            print(f"  + Dạng chữ thường: {clean_desc.lower()}")
            print(f"  + Dạng chữ hoa: {clean_desc.upper()}")
            print(f"- Danh sách hashtag: {tags}")
            print(f"  + Số lượng hashtag: {total_tags}\n")
            
        case "2":
            if not done:
                print("\n[CẢNH BÁO] Hệ thống chưa có dữ liệu! Vui lòng chọn chức năng 1 trước.\n")
                continue
            
            print("") 
            print("+============================================+")
            print("|           CHUẨN HÓA TÊN TÀI KHOẢN          |")
            print("+============================================+")
            print(f"- Tên tài khoản ban đầu               : {username}")
            
            new_username = "@" + username.strip().lower()
            print(f"- Tên tài khoản sau khi được chuẩn hóa: {new_username}\n")
            
        case "3":
            if not done:
                print("\n[CẢNH BÁO] Hệ thống chưa có dữ liệu! Vui lòng chọn chức năng 1 trước.\n")
                continue
             
            print("")   
            print("+============================================+")
            print("|      KIỂM TRA TÍNH HỢP LỆ CỦA HASHTAG      |")
            print("+============================================+")
            new_tag = input("Nhập hashtag muốn kiểm tra: ").strip()
            
            # Các bước kiểm tra điều kiện của hashtag
            if not new_tag:
                print("-> Thất bại: Hashtag không được rỗng!\n")
            elif not new_tag.startswith("#"):
                print("-> Thất bại: Hashtag phải bắt đầu bằng ký tự #\n")
            elif " " in new_tag:
                print("-> Thất bại: Hashtag không được chứa khoảng trắng\n")
            elif len(new_tag) < 2:
                print("-> Thất bại: Hashtag phải có ít nhất 2 ký tự (bao gồm cả #)\n")
            else:
                body = new_tag[1:]
                hop_le = True
                for char in body:
                    if not char.isalnum() and char != "_":
                        hop_le = False
                        break
                
                if hop_le:
                    print("-> Hashtag hợp lệ!")
                    # Nối thêm hashtag mới vào chuỗi `tags` hiện tại mà không dùng list
                    if tags == "":
                        tags = new_tag
                    else:
                        tags = tags + ", " + new_tag
                        
                    # Tính lại số lượng hashtag hiện tại trong chuỗi
                    total_tags = tags.count(",") + 1
                    print(f"-> Chuỗi hashtag hiện tại: {tags}")
                    print(f"-> Số lượng hashtag hiện tại: {total_tags}\n")
                else:
                    print("-> Thất bại: Ký tự sau dấu # chỉ được dùng chữ cái, chữ số hoặc dấu gạch dưới (_)\n")
            
        case "4":
            if not done:
                print("\n[CẢNH BÁO] Hệ thống chưa có dữ liệu! Vui lòng chọn chức năng 1 trước.\n")
                continue
                
            print("\n+============================================+")
            print("| TÌM KIẾM VÀ THAY THẾ TỪ KHÓA TRONG MÔ TẢ   |")
            print("+============================================+")
            find_word = input("Nhập từ khóa cần tìm: ")
            replace_word = input("Nhập từ khóa thay thế: ")
            
            if find_word in desc:
                count = desc.count(find_word)
                desc = desc.replace(find_word, replace_word)
                print(f"\n-> Tìm thấy từ khóa! Số lần xuất hiện: {count}")
                print(f"-> Mô tả sau khi thay thế: {desc}\n")
            else:
                print(f"\n-> Không tìm thấy từ khóa '{find_word}' trong mô tả video.\n")
            
        case "5":
            print("\nThoát chương trình!!! Cảm ơn bạn đã sử dụng.")
            break
            
        case _:
            print("\nLỰA CHỌN KHÔNG HỢP LỆ!!!!")
            print("VUI LÒNG NHẬP LỰA CHỌN TỪ 1 ĐẾN 5.\n")