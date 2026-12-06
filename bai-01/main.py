"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    if not bills:
        print("Chưa có hóa đơn nào.")
        return

    for idx, amt in enumerate(bills, start=1):
        print(f"{idx}. {money(amt)}")

    pts = total_points(bills)
    rank = tier(pts)
    print(f"Điểm: {pts} - Hạng: {rank}")


def _read_threshold():
    """Đọc và kiểm tra ngưỡng là số nguyên dương."""
    raw = input("Ngưỡng (đồng): ").strip()
    if not raw or not raw.isdigit():
        raise ValueError("Ngưỡng phải là số nguyên dương")
    val = int(raw)
    if val <= 0:
        raise ValueError("Ngưỡng phải là số nguyên dương")
    return val


def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    try:
        threshold = _read_threshold()
    except ValueError as err:
        print(f"Lỗi: {err}")
        return

    k = count_big(bills, threshold)
    print(f"Có {k} hóa đơn từ {money(threshold)} trở lên.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_history(bills)
        elif choice == "2":
            amt_text = input("Số tiền hóa đơn (đồng): ")
            try:
                added = add_bill(bills, amt_text)
                new_pts = total_points(bills)
                print(f"Đã thêm hóa đơn {money(added)}. Điểm mới: {new_pts}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            count_menu(bills)
        elif choice == "4":
            top = largest(bills)
            if top is None:
                print("Chưa có hóa đơn nào.")
            else:
                print(f"Hóa đơn lớn nhất: {money(top)}")
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()