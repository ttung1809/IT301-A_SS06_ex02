"""Chương trình CLI Ahamove Route."""

from lo_trinh import (
    make_route,
    check_name,
    insert_stop,
    remove_stop,
    reverse_route,
    rotate_route,
)


def parse_int(text):
    """Trả về int nếu `text` là số nguyên, ngược lại None."""
    try:
        return int(text.strip())
    except (ValueError, AttributeError):
        return None


def show_route(route):
    """In lộ trình dạng 1. A -> 2. B -> ..."""
    if not route:
        print("Lộ trình rỗng.")
        return
    parts = []
    for i, name in enumerate(route, 1):
        parts.append(f"{i}. {name}")
    print(" -> ".join(parts))


def handle_insert(route):
    """Xử lý chức năng 2 — chèn điểm dừng."""
    n = len(route)
    pos = parse_int(input("Vị trí chèn: ").strip())
    if pos is None:
        print("Lỗi: Vị trí phải là số nguyên")
        return
    if pos < 1 or pos > n + 1:
        print(f"Lỗi: Vị trí phải từ 1 đến {n + 1}")
        return

    name = input("Tên điểm dừng: ").strip()
    if not check_name(name):
        print("Lỗi: Tên điểm dừng không được để trống")
        return

    shifts = insert_stop(route, pos, name)
    print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")


def handle_remove(route):
    """Xử lý chức năng 3 — xóa điểm dừng."""
    n = len(route)
    if n == 0:
        print("Lỗi: Lộ trình rỗng, không có gì để xóa")
        return

    pos = parse_int(input("Vị trí xóa: ").strip())
    if pos is None:
        print("Lỗi: Vị trí phải là số nguyên")
        return
    if pos < 1 or pos > n:
        print(f"Lỗi: Vị trí phải từ 1 đến {n}")
        return

    name, shifts = remove_stop(route, pos)
    print(f"Đã xóa {name} (dịch {shifts} điểm).")


def handle_rearrange(route):
    """Xử lý chức năng 4 — sắp lại lộ trình (menu phụ)."""
    print("1. Đảo ngược  2. Bắt đầu từ điểm thứ k")
    sub = input("Chọn thao tác: ").strip()

    if sub == "1":
        swaps = reverse_route(route)
        print(f"Đã đảo ngược lộ trình (đổi chỗ {swaps} lần).")

    elif sub == "2":
        n = len(route)
        if n == 0:
            print("Lỗi: Lộ trình rỗng")
            return
        k = parse_int(input("Bắt đầu từ điểm thứ: ").strip())
        if k is None:
            print("Lỗi: Vị trí phải là số nguyên")
            return
        if k < 1 or k > n:
            print(f"Lỗi: Vị trí phải từ 1 đến {n}")
            return
        swaps = rotate_route(route, k)
        print(f"Đã xoay lộ trình, bắt đầu từ điểm thứ {k} (đổi chỗ {swaps} lần).")

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    route = make_route()

    while True:
        print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
        print("1. Xem lộ trình")
        print("2. Chèn điểm dừng")
        print("3. Xóa điểm dừng")
        print("4. Sắp lại lộ trình")
        print("5. Thoát")

        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            show_route(route)
        elif choice == "2":
            handle_insert(route)
        elif choice == "3":
            handle_remove(route)
        elif choice == "4":
            handle_rearrange(route)
        elif choice == "5":
            break
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()