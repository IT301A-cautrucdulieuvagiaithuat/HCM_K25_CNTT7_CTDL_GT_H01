
# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 04
- **Họ tên:** Bùi Minh Đức
- **Lớp:** CNTT7
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:*https://chatgpt.com/share/6b20a865-faac-83ec-abbf-665b9fb068c3*

## 4.6. Ô tô rời hàng chờ

> Chấm trực tiếp trên file autofix/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file autofix/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                               [100%]
2 passed in 0.02s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("PS-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có PS-111, ô tô đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng PS-111, PS-222, PS-333; ô tô cuối rời hàng, sau đó thêm PS-444
   roi_hang trả True; to_list() = ['PS-111', 'PS-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm PS-444: to_list() = ['PS-111', 'PS-222', 'PS-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng PS-111, PS-222; gọi roi_hang("PS-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['PS-111', 'PS-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Không có |
| TH2. Hàng chỉ có 1 ô tô, ô tô đó rời hàng | Đúng | Không có |
| TH3. Ô tô cuối rời hàng, sau đó thêm 1 ô tô mới | Đúng | Không có |
| TH4. Mã phiếu sửa không có trong hàng | Đúng | Không có |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Vì trường hợp xấu nhất phải duyệt qua toàn bộ n node trong hàng đợi. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Vì chỉ cần cập nhật liên kết next, head hoặc tail và giảm kích thước hàng đợi. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không. Mặc dù danh sách liên kết đôi có thể truy cập trực tiếp node đứng trước thông qua prev, nhưng vẫn phải duyệt qua các node để tìm mã phiếu sửa cần xóa.

Trong trường hợp xấu nhất, việc tìm kiếm mất O(n) và việc gỡ node mất O(1).

Do đó, độ phức tạp tổng thể vẫn là:

O(n) + O(1) = O(n).
