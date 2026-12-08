# PHÂN TÍCH & THIẾT KẾ — AHAMOVE ROUTE CLI

## 1. Cấu trúc dữ liệu

`route` là `list` các chuỗi (tên điểm dừng), giữ thứ tự đi.
Vị trí người dùng nhập là **1-based** (1..n hoặc 1..n+1).
Trong code, chỉ số mảng là **0-based**.

Các thao tác đều làm **tại chỗ** trên `route`:
- không dùng `insert`, `pop(i)`, `reverse()`, `reversed()`, `[::-1]`, cắt lát;
- không tạo list mới;
- chỉ dùng vòng lặp, gán, hoán đổi qua biến tạm.

---

## 2. Input/Output từng chức năng

### Chức năng 1 — Xem lộ trình

- In dạng `1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...`
- Lộ trình rỗng: in `Lộ trình rỗng.` (không lỗi).

### Chức năng 2 — Chèn điểm dừng

- Input: `pos` (1..n+1), `name` (không rỗng).
- Output: `Đã chèn vào vị trí <pos> (dịch <k> điểm).`
- `<k> = n - pos + 1`.
- Lỗi:
  - `pos` không phải số nguyên → `Lỗi: Vị trí phải là số nguyên`
  - `pos` ngoài 1..n+1 → `Lỗi: Vị trí phải từ 1 đến <n+1>`
  - `name` trống → `Lỗi: Tên điểm dừng không được để trống`

### Chức năng 3 — Xóa điểm dừng

- Input: `pos` (1..n).
- Output: `Đã xóa <name> (dịch <k> điểm).`
- `<k> = n - pos`.
- Lỗi:
  - route rỗng → `Lỗi: Lộ trình rỗng, không có gì để xóa`
  - `pos` không nguyên / ngoài 1..n → như trên.

### Chức năng 4 — Sắp lại lộ trình

Menu phụ: `1. Đảo ngược  2. Bắt đầu từ điểm thứ k`

- `1` → gọi `reverse_route`, in `Đã đảo ngược lộ trình (đổi chỗ <s> lần).`
- `2` → hỏi `k` (1..n), gọi `rotate_route`, in
  `Đã xoay lộ trình, bắt đầu từ điểm thứ <k> (đổi chỗ <s> lần).`
  - route rỗng → `Lỗi: Lộ trình rỗng`
  - `k` không nguyên / ngoài 1..n → như trên.
- Submenu sai → `Lựa chọn không hợp lệ.`

### Chức năng 5 — Thoát.

---

## 3. Số điểm phải dịch khi chèn/xóa

Cho lộ trình dài `n`:

| Vị trí 1-based | Chèn (dịch) | Xóa (dịch) |
|---|---|---|
| Đầu (1) | `n` | `n - 1` |
| Giữa (≈ n/2) | `≈ n/2 + 1` | `≈ n/2` |
| Cuối (n+1 chèn / n xóa) | `0` | `0` |

- Worst case cho một thao tác chèn/xóa: `O(n)` (do phải dịch `O(n)` phần tử).
- Không dịch (chèn cuối, xóa cuối) là `O(1)` — trường hợp tốt nhất.

Điều này chính là lý do đề bài đếm số điểm phải dịch: cho thấy chèn/xóa giữa danh sách tốn `O(n)`.

---

## 4. Vì sao `rotate_route` dùng ba lần đảo

Gọi `A = route[0 : k-1]`, `B = route[k-1 : n]` (tách theo ý niệm, không cắt lát thật).
Muốn kết quả `B + A` (bắt đầu từ điểm thứ `k`, các điểm trước dời xuống cuối).

Ba lần đảo:
1. Đảo `A` → `Aᴿ B`
2. Đảo `B` → `Aᴿ Bᴿ`
3. Đảo toàn bộ → `(Aᴿ Bᴿ)ᴿ = B A` ✔

Mỗi lần đảo dùng hai chỉ số (đầu/cuối) tiến vào giữa, mỗi bước hoán đổi hai phần tử.

### Chạy tay trên 5 điểm mẫu, `k = 3`

Lộ trình ban đầu: `[A, B, C, D, E]` (`A` = Kho Quận 1, …, `E` = Thảo Điền).
Mong đợi: bắt đầu từ điểm thứ 3 → `[C, D, E, A, B]`.

| Bước | Đoạn đảo (0-based) | Trước | Sau | Đổi chỗ bước này |
|---:|---|---|---|---:|
| 0 | — | `A B C D E` | `A B C D E` | 0 |
| 1 | `[0, 1]` | `A B C D E` | `B A C D E` | 1 |
| 2 | `[2, 4]` | `B A C D E` | `B A E D C` | 1 |
| 3 | `[0, 4]` | `B A E D C` | `C D E A B` | 2 |
| **Tổng** | | | | **4** |

Công thức số lần đổi chỗ:
`floor((k-1)/2) + floor((n-k+1)/2) + floor(n/2)`
Với `n = 5, k = 3`: `1 + 1 + 2 = 4` ✔

### Tổng quát

- Số lần đổi chỗ ≈ `(k-1)/2 + (n-k+1)/2 + n/2 = n` → `O(n)`.
- Bộ nhớ phụ: **O(1)** (chỉ vài biến chỉ số + biến tạm khi hoán đổi).
- Cách cắt lát (dựng `route[k-1:] + route[:k-1]`) sẽ tốn **O(n)** bộ nhớ phụ — vi phạm yêu cầu "tại chỗ" của đề.

---

## 5. Bẫy dữ liệu

- **Bẫy 1**: chèn cuối `k = 0`, chèn đầu `k = n`; xóa cuối `k = 0`. Code tính đúng theo công thức trên.
- **Bẫy 2**: chèn dịch từ cuối về (`i = n → pos`), xóa dịch từ đầu ra (`i = pos-1 → n-2`). Sai chiều sẽ ghi đè.
- **Bẫy 3**: `k = 1` → `rotate_route` trả `0`, không đổi gì; `k = n` → đưa điểm cuối lên đầu đúng.
- **Bẫy 4**: 200.000 điểm, xoay trong `O(n)` (~200.000 phép đổi chỗ), dưới 2 giây.
- **Bẫy 5**: mọi lỗi nhập đều in `Lỗi: ...` và quay về menu, không dừng chương trình.