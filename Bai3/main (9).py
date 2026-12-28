"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            print("1. Theo giờ chiếu")
            print("2. Theo ghế trống")
            mode = input("Xếp theo (1-2): ").strip()
            if mode == "1":
                sorted_shows, passes = sort_shows(shows, "gio")
            elif mode == "2":
                sorted_shows, passes = sort_shows(shows, "ghe")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                continue
            for show in sorted_shows:
                code, film, time_text, seats = show
                if seats == 0:
                    seat_text = "Hết vé"
                else:
                    seat_text = f"{seats} ghế trống"
                print(f"{code} | {time_text} | {film} | {seat_text}")
            print(f"(xếp xong sau {passes} lượt)")
        elif choice == "2":
            code = input("Mã suất: ")
            film = input("Tên phim: ")
            time_text = input("Giờ chiếu (HH:MM): ")
            seats_text = input("Số ghế trống: ")
            try:
                new_code = add_show(
                    shows, code, film, time_text, seats_text
                )
                print(f"Đã thêm suất {new_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            code = input("Mã suất: ")
            qty_text = input("Số vé: ")
            try:
                remaining = book(shows, code, qty_text)
                print(
                    f"Đặt vé thành công. "
                    f"Suất {code.strip().upper()} còn {remaining} ghế"
                )
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập 1-4.")


if __name__ == "__main__":
    main()
