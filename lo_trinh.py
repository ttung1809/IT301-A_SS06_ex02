"""Các thao tác trên lộ trình Ahamove, làm tại chỗ, không dùng insert/pop/reverse/slicing."""


def make_route():
    """Trả về 5 điểm dừng mẫu."""
    return [
        "Kho Quận 1",
        "Chợ Bến Thành",
        "Nhà thờ Đức Bà",
        "Landmark 81",
        "Thảo Điền",
    ]


def check_name(name):
    """Kiểm tra tên điểm dừng hợp lệ: không rỗng sau khi bỏ khoảng trắng."""
    return len(name.strip()) > 0


def insert_stop(route, pos, name):
    """Chèn `name` vào vị trí `pos` (1-based).

    Trả về số điểm phải dịch sang phải.
    """
    n = len(route)
    route.append(name)                    # tăng chiều dài thêm 1
    shifts = n - pos + 1                  # số điểm bị đẩy sang phải
    # Dịch từ cuối về để không ghi đè dữ liệu chưa dịch
    for i in range(n, pos - 1, -1):
        route[i] = route[i - 1]
    route[pos - 1] = name
    return shifts


def remove_stop(route, pos):
    """Xóa phần tử ở vị trí `pos` (1-based).

    Trả về (tên đã xóa, số điểm phải dịch sang trái).
    """
    n = len(route)
    name = route[pos - 1]
    shifts = n - pos                      # số điểm phía sau phải dồn lên
    # Dịch từ trước ra sau để không ghi đè dữ liệu chưa dịch
    for i in range(pos - 1, n - 1):
        route[i] = route[i + 1]
    del route[-1]                         # cắt phần tử cuối (đã dồn trùng)
    return name, shifts


def reverse_range(route, left, right):
    """Đảo đoạn [left, right] (0-based, bao gồm hai đầu). Trả về số lần đổi chỗ."""
    swaps = 0
    while left < right:
        route[left], route[right] = route[right], route[left]
        left += 1
        right -= 1
        swaps += 1
    return swaps


def reverse_route(route):
    """Đảo toàn bộ lộ trình tại chỗ. Trả về số lần đổi chỗ."""
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm thứ `k` (1-based).

    Ý tưởng: gọi A = route[:k-1], B = route[k-1:], muốn kết quả B+A.
    Dùng ba lần đảo: đảo A, đảo B, đảo toàn bộ.
    Không dùng slicing, không tạo list mới. Trả về tổng số lần đổi chỗ.
    """
    n = len(route)
    if n <= 1 or k <= 1 or k > n:
        return 0
    swaps = reverse_range(route, 0, k - 2)
    swaps += reverse_range(route, k - 1, n - 1)
    swaps += reverse_range(route, 0, n - 1)
    return swaps