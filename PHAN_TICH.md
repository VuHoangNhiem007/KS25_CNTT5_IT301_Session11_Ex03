
# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| Xem mẫu in | Chọn chức năng `1` | In danh sách mẫu, mỗi mẫu có số thứ tự | Không có mẫu thì danh sách rỗng |
| Thêm mẫu in | Chọn `2`, nhập chuỗi mẫu | Thêm mẫu vào danh sách và in `Đã thêm mẫu 4.` | Mẫu rỗng hoặc dài hơn 200 ký tự: `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự`. Mẫu sai ngoặc: in `Lỗi: <thông báo lỗi>` |
| Kiểm tra mẫu | Chọn `3`, chọn cách kiểm tra và nhập chuỗi | Cách 1: in `Hợp lệ`. Cách 2: nếu không lỗi thì in `Hợp lệ` | Cách 1: in `Không hợp lệ`. Cách 2: in lỗi đầu tiên kèm vị trí |
| Thoát | Chọn `4` | In `Đã lưu các mẫu in. Tạm biệt!` và kết thúc | Lựa chọn menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |
| Menu phụ | Chọn `1` hoặc `2` | Tiếp tục nhập mẫu để kiểm tra | Nhập lựa chọn khác: `Lựa chọn không hợp lệ.` rồi hỏi lại |

### Các trường hợp kiểm tra đặc biệt

| Dữ liệu | Kết quả mong đợi |
|---|---|
| `([)]` | `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2` |
| `"{" "}"` | Hợp lệ vì ngoặc nằm trong nháy kép |
| `Lời cảm ơn "hẹn gặp lại` | `Vị trí 12: dấu nháy kép chưa được đóng` |
| `a)(` | `Vị trí 2: dấu ')' không có dấu mở` |
| `{[(` | `Vị trí 3: dấu '(' chưa được đóng` |
| `Phí ship)` | `Vị trí 9: dấu ')' không có dấu mở` |
| Chuỗi rỗng khi thêm | `Mẫu in phải có từ 1 đến 200 ký tự` |
| Chuỗi dài hơn 200 ký tự khi thêm | `Mẫu in phải có từ 1 đến 200 ký tự` |

## 2. Luồng chương trình

### 2.1. Kiểm tra mẫu in

1. Tạo một `LinkedStack` rỗng.
2. Duyệt từng ký tự từ trái sang phải, vị trí bắt đầu từ 1.
3. Nếu gặp dấu nháy kép `"`, bật hoặc tắt chế độ văn bản nguyên văn.
4. Nếu đang ở trong nháy kép thì bỏ qua các ký tự khác.
5. Nếu gặp ngoặc mở `(`, `[` hoặc `{`, đưa ký tự và vị trí vào ngăn xếp.
6. Nếu gặp ngoặc đóng `)`, `]` hoặc `}`:
   - Nếu ngăn xếp rỗng, báo ngoặc đóng không có ngoặc mở.
   - Nếu ngoặc đóng không khớp với ngoặc mở trên đỉnh, báo lỗi không khớp và vị trí ngoặc mở.
   - Nếu khớp, lấy ngoặc mở ra khỏi ngăn xếp.
7. Khi duyệt hết chuỗi:
   - Nếu còn nháy kép chưa đóng, báo vị trí dấu nháy.
   - Nếu còn ngoặc mở, báo ngoặc mở trên đỉnh ngăn xếp.
   - Nếu không còn lỗi, trả về `None`.

### 2.2. Thêm mẫu in

1. Nhận chuỗi từ người dùng.
2. Gọi `clean()` để bỏ khoảng trắng hai đầu.
3. Kiểm tra chuỗi có từ 1 đến 200 ký tự.
4. Gọi `check_template()` để kiểm tra ngoặc.
5. Nếu có lỗi, phát sinh `ValueError` với nội dung lỗi.
6. Nếu hợp lệ, thêm mẫu vào danh sách và trả về mẫu vừa thêm.

### 2.3. Chương trình menu

1. Tạo danh sách mẫu ban đầu bằng `make_templates()`.
2. Hiển thị menu chính và nhận lựa chọn.
3. Thực hiện chức năng xem, thêm hoặc kiểm tra mẫu.
4. Nếu lựa chọn sai, in thông báo và tiếp tục vòng lặp.
5. Chỉ kết thúc chương trình khi người dùng chọn chức năng 4.

## 3. Chạy tay check_template

### 3.1. Mẫu `Giảm (10%]`

Vị trí ký tự:

- `G` ở vị trí 1
- `i` ở vị trí 2
- `ả` ở vị trí 3
- `m` ở vị trí 4
- Khoảng trắng ở vị trí 5
- `(` ở vị trí 6
- `1` ở vị trí 7
- `0` ở vị trí 8
- `%` ở vị trí 9
- `]` ở vị trí 10

| Ký tự | Vị trí | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---:|---|---|
| `(` | 6 | `[(, 6]` | Đưa ngoặc mở vào ngăn xếp |
| `]` | 10 | `[(, 6]` | Không khớp với `(` ở vị trí 6 |

Kết quả:

`Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6`

### 3.2. Mẫu `([)]`

| Ký tự | Vị trí | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---:|---|---|
| `(` | 1 | `[(, 1]` | Đưa ngoặc mở vào ngăn xếp |
| `[` | 2 | `[(, 1; [, 2]` | Đưa ngoặc mở vào ngăn xếp |
| `)` | 3 | `[(, 1; [, 2]` | Không khớp với `[` ở vị trí 2 |

Kết quả:

`Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`

Ký tự `)` phải khớp với `(`, nhưng ngoặc mở gần nhất hiện tại là `[`. Vì vậy mẫu sai ngay tại vị trí 3.

## 4. Big-O và bộ nhớ

Gọi `n` là độ dài chuỗi mẫu in.

| Thao tác | Độ phức tạp |
|---|---|
| `LinkedStack.push()` | O(1) |
| `LinkedStack.pop()` | O(1) |
| `LinkedStack.peek()` | O(1) |
| `LinkedStack.is_empty()` | O(1) |
| `LinkedStack.size()` | O(1) |
| `check_template()` | O(n) |
| `is_balanced()` | O(n) |
| `add_template()` | O(n) |

`check_template()` duyệt chuỗi tối đa một lần. Mỗi ký tự chỉ được xử lý một số thao tác có độ phức tạp O(1), nên tổng thời gian là O(n).

Bộ nhớ ngăn xếp tối đa là O(n). Trường hợp ngăn xếp chiếm nhiều bộ nhớ nhất là khi mẫu gồm toàn dấu ngoặc mở, ví dụ `(((((` hoặc `([{([{`, vì không có ngoặc đóng để lấy phần tử ra.

Với giới hạn mẫu tối đa 200 ký tự, ngăn xếp chỉ cần lưu tối đa 200 phần tử.
