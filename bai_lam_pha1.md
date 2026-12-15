# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 04
- **Họ tên:*Bùi Minh Đức*
- **Lớp:*CNTT7*
- **Link repository:**
- **Hệ điều hành (Windows/macOS):*Window*
- **Phiên bản Python (gõ `python --version`):*3.10*

## 4.1. Phân tích độ phức tạp

| Hàm       | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---        |---                               |---              |
| tim_o_to  |0(n)  |vì trường hợp tốt nhất là ma phieu ở đầu sẽ là 0(1) còn ở cuối sẽ là 0(n) |
| loc_trung |0(n)| trường hợp tốt nhất là ma phieu không trùng còn trường hợp xấu nhất mã phiếu trùng vẫn là (n)
 |
| goi_het |0(n) |tốt nhất và xấu nhất đề phải vòng lặp và append vào |

## 4.2. Hàng ô tô chờ sửa

> Chấm trực tiếp trên file autofix/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X ] enqueue
- [X ] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X ] size

## 4.3. Lịch sửa chữa có nút Hoàn tác

> Chấm trực tiếp trên file autofix/lich_sua.py.

- [X ] huy_sua
- [ X] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file autofix/lich_sua.py.

- [X ] hoan_tac đẩy thao tác vào _lam_lai
- [X ] lam_lai
- [x ] dat_sua, huy_sua xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file autofix/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
AFA

```

### b) Tên lỗi Python báo

```text
IndexError

```

### b) Nguyên nhân

Trường hợp cơ sở chỉ kiểm tra 1 ký tự