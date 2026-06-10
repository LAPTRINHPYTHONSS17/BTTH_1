def validate_menu_input(prompt_text):
    """Bẫy 5: Kiểm tra đầu vào menu phải là số nguyên."""
    while True:
        user_input = input(prompt_text).strip()
        if user_input.isdigit():
            return int(user_input)
        else:
            print("Lựa chọn phải là số nguyên, vui lòng nhập lại.")


def add_and_analyze_song(playlist):
    """Chức năng 1: Thêm bài hát mới & Phân tích dữ liệu."""
    print("\n--- THÊM BÀI HÁT MỚI ---")
    song_title = input("Nhập tên bài hát: ").strip()
    artist_name = input("Nhập tên nghệ sĩ: ").strip()
    
    # Bẫy 1: Dữ liệu chuỗi bị rỗng
    if not song_title or not artist_name:
        print("Tên bài hát và Nghệ sĩ không được để trống.")
        return

    genres_input = input("Nhập danh sách thể loại, cách nhau bởi dấu phẩy: ")

    # Chuẩn hóa String
    clean_title = song_title.title()
    clean_artist = artist_name.upper()

    # Xử lý chuỗi genres thành list và làm sạch khoảng trắng từng phần tử
    raw_genres = genres_input.split(",")
    genre_list = []
    for g in raw_genres:
        clean_g = g.strip()
        if clean_g:  # Bỏ qua nếu có dấu phẩy thừa tạo ra chuỗi rỗng
            genre_list.append(clean_g)

    # Hiển thị kết quả chuẩn hóa
    print("\nThông tin bài hát sau khi chuẩn hóa:")
    print(f"Tên bài hát: {clean_title}")
    print(f"Nghệ sĩ: {clean_artist}")
    print(f"Danh sách thể loại: {genre_list}")
    print(f"Số lượng thể loại: {len(genre_list)}")

    # Ghép chuỗi và thêm vào playlist
    formatted_song = f"{clean_title} - {clean_artist}"
    playlist.append(formatted_song)
    print(f"\nĐã thêm bài hát vào Playlist: {formatted_song}")


def manage_playlist_menu(playlist):
    """Chức năng 2: Quản lý danh sách phát (Menu con)."""
    while True:
        print("\n========== QUẢN LÝ DANH SÁCH PHÁT ==========")
        print("1. Chèn bài hát vào vị trí bất kỳ")
        print("2. Xóa bài hát theo tên chính xác")
        print("3. Xóa bài hát cuối cùng")
        print("4. Xem Playlist")
        print("5. Quay lại menu chính")
        print("============================================")
        
        sub_choice = validate_menu_input("Chọn chức năng con (1-5): ")

        if sub_choice == 1:
            print("\n--- CHÈN BÀI HÁT VÀO PLAYLIST ---")
            index_input = input("Nhập vị trí index muốn chèn: ").strip()
            
            # Kiểm tra xem index nhập vào có phải số hay không
            if not index_input.isdigit():
                print("Vị trí chèn không hợp lệ. Bài hát sẽ được thêm vào cuối Playlist.")
                insert_index = len(playlist)
            else:
                insert_index = int(index_input)
                # Bẫy 2: Lỗi vị trí Index quá giới hạn
                if insert_index < 0 or insert_index > len(playlist):
                    print("Vị trí chèn không hợp lệ. Bài hát sẽ được thêm vào cuối Playlist.")
                    insert_index = len(playlist)

            # Nhập thông tin bài hát mới để chèn
            song_title = input("Nhập tên bài hát: ").strip()
            artist_name = input("Nhập tên nghệ sĩ: ").strip()
            if not song_title or not artist_name:
                print("Tên bài hát và Nghệ sĩ không được để trống. Hủy thao tác chèn.")
                continue
                
            genres_input = input("Nhập danh sách thể loại, cách nhau bởi dấu phẩy: ")
            
            clean_title = song_title.title()
            clean_artist = artist_name.upper()
            genre_list = [g.strip() for g in genres_input.split(",") if g.strip()]

            print("\nThông tin bài hát sau khi chuẩn hóa:")
            print(f"Tên bài hát: {clean_title}")
            print(f"Nghệ sĩ: {clean_artist}")
            print(f"Danh sách thể loại: {genre_list}")
            print(f"Số lượng thể loại: {len(genre_list)}")

            formatted_song = f"{clean_title} - {clean_artist}"
            
            if insert_index == len(playlist):
                playlist.append(formatted_song)
                print(f"\nĐã thêm bài hát vào cuối Playlist: {formatted_song}")
            else:
                playlist.insert(insert_index, formatted_song)
                print(f"\nĐã chèn bài hát vào vị trí index {insert_index}: {formatted_song}")

        elif sub_choice == 2:
            print("\n--- XÓA BÀI HÁT THEO TÊN ---")
            song_to_remove = input("Nhập chính xác tên bài hát cần xóa: ").strip()
            # Bẫy 3: Kiểm tra phần tử tồn tại trước khi dùng .remove() để tránh crash
            if song_to_remove in playlist:
                playlist.remove(song_to_remove)
                print(f"Đã xóa bài hát khỏi Playlist: {song_to_remove}")
            else:
                print("Bài hát không tồn tại trong Playlist.")

        elif sub_choice == 3:
            print("\n--- XÓA BÀI HÁT CUỐI CÙNG ---")
            # Bẫy 4: Kiểm tra playlist rỗng khi thực hiện pop
            if len(playlist) == 0:
                print("Playlist hiện đang trống, không thể xóa.")
            else:
                removed_song = playlist.pop()
                print(f"Đã xóa bài hát cuối cùng: {removed_song}")

        elif sub_choice == 4:
            print("\n--- PLAYLIST HIỆN TẠI ---")
            if len(playlist) == 0:
                print("[Playlist trống]")
            else:
                for idx, song in enumerate(playlist, start=1):
                    print(f"{idx}. {song}")
            print("-------------------------")
            print(f"Tổng số bài hát hiện có: {len(playlist)}")

        elif sub_choice == 5:
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5.")


def search_and_replace_song(playlist):
    """Chức năng 3: Tìm kiếm và Thay thế tên bài hát (Cắt - Sửa - Ghép)."""
    print("\n--- TÌM KIẾM VÀ THAY THẾ TÊN BÀI HÁT ---")
    search_keyword = input("Nhập từ khóa cần tìm: ").strip()
    replace_keyword = input("Nhập từ khóa thay thế: ").strip()

    replaced_count = 0
    changed_songs = []

    # Duyệt qua danh sách để tìm kiếm không phân biệt hoa thường
    for i in range(len(playlist)):
        current_song = playlist[i]
        if search_keyword.lower() in current_song.lower():
            # Thực hiện thay thế chuỗi (Tính bất biến của String -> tạo chuỗi mới)
            # Tìm vị trí xuất hiện thực tế để thay thế chính xác case hoặc dùng replace mặc định
            # Để đơn giản và chính xác theo yêu cầu đề bài:
            new_song = current_song.replace(search_keyword, replace_keyword)
            # Trường hợp từ khóa lệch hoa thường, ta xử lý linh hoạt:
            if new_song == current_song: 
                # Nếu replace trực tiếp không đổi (do lệch hoa thường), ta dùng chuỗi lowercase tìm vị trí
                idx = current_song.lower().find(search_keyword.lower())
                new_song = current_song[:idx] + replace_keyword + current_song[idx + len(search_keyword):]

            changed_songs.append(f"{current_song}  ->  {new_song}")
            playlist[i] = new_song  # Cập nhật lại List
            replaced_count += 1

    if replaced_count > 0:
        print("\nCác bài hát đã được thay đổi:")
        for idx, item in enumerate(changed_songs, start=1):
            print(f"{idx}. {item}")
        print(f"\nTổng số lần thay thế thành công: {replaced_count}")
    else:
        print("Không tìm thấy bài hát nào chứa từ khóa này.")


def sort_playlist_menu(playlist):
    """Chức năng 4: Sắp xếp danh sách phát."""
    print("\n--- SẢN XẾP DANH SÁCH PHÁT ---")
    print("1. Sắp xếp A-Z")
    print("2. Đảo ngược danh sách")
    sort_choice = validate_menu_input("Chọn kiểu sắp xếp: ")

    if sort_choice == 1:
        playlist.sort()
        print("\nĐã sắp xếp Playlist theo thứ tự A-Z.")
    elif sort_choice == 2:
        playlist.reverse()
        print("\nĐã đảo ngược thứ tự Playlist.")
    else:
        print("Kiểu sắp xếp không hợp lệ.")
        return

    print("\n--- PLAYLIST SAU KHI THAO TÁC ---")
    for idx, song in enumerate(playlist, start=1):
        print(f"{idx}. {song}")


def main():
    """Hàm điều khiển chính của chương trình."""
    current_playlist = []

    while True:
        print("\n========== HỆ THỐNG QUẢN LÝ PLAYLIST SPOTIFY ==========")
        print("1. Thêm bài hát mới & Phân tích dữ liệu")
        print("2. Quản lý danh sách phát")
        print("3. Tìm kiếm và thay thế tên bài hát")
        print("4. Sắp xếp danh sách phát")
        print("5. Thoát chương trình")
        print("=======================================================")
        
        main_choice = validate_menu_input("Chọn chức năng (1-5): ")

        if main_choice == 1:
            add_and_analyze_song(current_playlist)
            
        elif main_choice in [2, 3, 4]:
            # Bẫy 4: Thao tác khi playlist rỗng
            if len(current_playlist) == 0:
                print("\nPlaylist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1).")
            elif main_choice == 2:
                manage_playlist_menu(current_playlist)
            elif main_choice == 3:
                search_and_replace_song(current_playlist)
            elif main_choice == 4:
                sort_playlist_menu(current_playlist)
                
        elif main_choice == 5:
            print("\nDữ liệu Playlist đã được lưu. Đóng hệ thống Spotify Curation.")
            break
        else:
            print("Lựa chọn không nằm trong menu (1-5), vui lòng nhập lại.")


if __name__ == "__main__":
    main()