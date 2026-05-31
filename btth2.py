playlist = []
sub_menu_case_1 = '''
--- THÊM BÀI HÁT ---
1. Thêm vào cuối danh sách
2. Chèn vao vị trí cụ thể
'''
sub_menu_case_3 = '''
--- XÓA BÀI HẤT ---
1. Xóa theo tên bài hát
2. Xóa theo số thừ tự
'''
sub_menu_case_4 = '''
--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---
1. Sắp xếp danh sách phát theo bảng chữ cái A-Z
2. Hiển thị 3 bài hát đầu tiên
'''

while True:
    choice = input('''
========== MENU QUẢN LÝ DANH SÁCH PHÁT ==========
1. Thêm bài hát vào danh sách phát
2. Xem danh sách phát
3. Xóa bài hát khỏi danh sách
4. Sắp xếp và trích xuất danh sách
5. Thoát chương trình
=================================================
Nhập lựa chọn của bạn: ''')
    if choice.isdigit():
        choice = int(choice)
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        continue
    
    match choice:
        case 1:
            print(sub_menu_case_1)
            sub_choice = input("Nhập lựa chọn của bạn: ")
            
            if sub_choice.isdigit():
                sub_choice = int(sub_choice)
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                continue
            
            if sub_choice == 1:
                new_music = input("Nhập bài hát bạn muốn thêm: ").strip()
                playlist.append(new_music)
                print(f"Đã thêm {new_music} vào danh sách.")
                print(f"Hiện đang có {len(playlist)} bài hát trong danh sách")
                
            elif sub_choice == 2:
                index = int(input("Nhập vị trí bạn muốn thêm: "))
                new_music = input("Nhập bài hát bạn muốn thêm: ").strip()
                playlist.insert(index, new_music)
                print(f"Đã thêm {new_music} vào danh sách.")
                print(f"Hiện đang có {len(playlist)} bài hát trong danh sách")
            
            else:
                print("Lựa chọn không hợp lệ")
                
        case 2:
            if not playlist:
                print("Danh sách phát hiện đang trống!")
                continue
            print("--- DANH SÁCH PHÁT ---")
            for index, music in enumerate(playlist, start=1):
                print(f"{index}. {music}")
            print(f"Tổng số bài hát: {len(playlist)}")
        case 3:
            if not playlist:
                print("Danh sách phát hiện đang trống!")
                continue
            print(sub_menu_case_3)
            sub_choice = input("Nhập lựa chọn của bạn: ")
            
            if sub_choice.isdigit():
                sub_choice = int(sub_choice)
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                continue
            is_found = False
            if sub_choice == 1:
                input_music = input("Nhập vào tên bài hát bạn muốn xóa: ")
                for index, music in enumerate(playlist):
                    if input_music == music:
                        is_found = True
                        playlist.remove(input_music)
                        print(f"Đã xóa bài hát {input_music} khỏi danh sách ")
                        break
                if is_found == False:
                    print(f"Không tìm thấy {input_music} trong danh sách")
                    
            elif sub_choice == 2:
                index = int(input("Nhập vị trí bạn muốn xóa: "))
                if index < 0 or index > len(playlist) - 1:
                    print("Vị trí không hợp lệ!!")
                    continue
                music_delete = playlist.pop(index)
                print(f"Đã xóa bài hát {music_delete} ra khỏi danh sách")
            else:
                print("Lựa chọn không hợp lệ")

        case 4: 
            if not playlist:
                print("Danh sách phát hiện đang trống!")
                continue
            print(sub_menu_case_4)
            sub_choice = input("Nhập lựa chọn của bạn: ")
            
            if sub_choice.isdigit():
                sub_choice = int(sub_choice)
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                continue
            
            if sub_choice == 1:
                sort_playlist = sorted(playlist)
                print("--- DANH SÁCH PHÁT ---")
                for index, music in enumerate(sort_playlist, start=1):
                    print(f"{index}. {music}")
            elif sub_choice == 2:
                print("--- DANH SÁCH PHÁT ---")
                for i in range(3):
                    print(f"{i}. {playlist[i]}")
            else:
                print("Lựa chọn không hợp lệ")
                
        case 5:
            print('Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!')
            break
        
        case _:
            print("Lỗi cú pháp!!!!")
            
            
'''
- input: 
    lựa chọn menu
    index nhạc
    tên nhạc
    
- output
    dữ liệu đc chuẩn hóa
    thong báo thao tác hc lỗi
    
- các phương thức cần dùng: enumerate,strip, append, isdigit, sorted, pop, remove, len

'''