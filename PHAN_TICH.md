# Phân tích lỗi: nút "Phát ngay" của danh sách phát Zing MP3

Danh sách phát là danh sách liên kết đơn có `head` (bài đầu), `tail` (bài cuối), `size` (số bài). Gọi n là số bài.

## 1. Vết chạy của mã cũ

Mình chạy lại bản cũ (`play_now` gỡ node rồi `add_first`) trên chính kịch bản của đề, ghi lại chuỗi tính từ `head`, node mà `tail` đang trỏ tới, và `size` sau mỗi bước. Kết quả trùng khớp từng dòng với kết quả lỗi trên Console trong đề.

| Bước | Chuỗi từ `head` | `tail` trỏ tới | `size` |
|---|---|---|---|
| Ban đầu | ZM001 → ZM002 → ZM003 → ZM004 | ZM004 | 4 |
| `play_now(ZM003)` | ZM003 → ZM001 → ZM002 → ZM004 | ZM004 | **5** (sai, phải là 4) |
| `play_now(ZM004)` | ZM004 → ZM003 → ZM001 → ZM002 | ZM004 **cũ, đã bị gỡ khỏi chuỗi** | 6 |
| `play_now(ZM004)` lần nữa | ZM004 → **ZM004** → ZM003 → ZM001 → ZM002 | ZM004 cũ, đã bị gỡ | 7 |
| `play_now(ZM999)` | **ZM999** → ZM004 → ZM004 → ZM003 → ZM001 → ZM002 | ZM004 cũ, đã bị gỡ | 8 |
| `add_last(ZM005)` | ZM999 → ZM004 → ZM004 → ZM003 → ZM001 → ZM002 (**không có ZM005**) | ZM005, nằm ngoài chuỗi | 9 |

## 2. Trả lời từng câu hỏi

**Lần gọi đầu: dòng nào làm `size` tăng, thiếu lệnh nào để bù?** Dòng `playlist.add_first(code)` làm `size` tăng 1. Trước đó, lệnh gỡ node `prev.next = prev.next.next` chỉ nối lại liên kết mà không giảm `size`. Thiếu `playlist.size -= 1` ngay sau khi gỡ. (Cách mình chọn trong bản sửa còn gọn hơn: chuyển **chính node đó** lên đầu, không tạo node mới, nên `size` không phải tăng hay giảm.)

**Lần gọi thứ hai (`ZM004` đang ở cuối): sau khi gỡ, `tail` trỏ tới node nào? Cần thêm lệnh gì, ở đâu?** `tail` vẫn trỏ tới node ZM004 cũ, trong khi node đó đã bị gỡ khỏi chuỗi (`ZM002.next` giờ là `None`). Cần thêm: ngay sau khi nối lại, nếu node vừa gỡ là `tail` thì `playlist.tail = prev` (bài đứng trước nó).

**Lần gọi thứ ba (`ZM004` đang ở đầu): vòng `while` có xét `head` không? Vì sao có hai bài ZM004?** Không. Vòng `while` chỉ kiểm tra `prev.next.value`, tức bắt đầu từ node thứ hai, nên `head` không bao giờ được so sánh. Vì ZM004 đang là `head`, vòng lặp duyệt hết mà không thấy, không gỡ gì; rồi mã vẫn chạy tiếp `add_first(code)` tạo node ZM004 mới đặt lên trước `head` cũ. Kết quả có hai node ZM004. Cần kiểm tra riêng trường hợp `head` trước vòng lặp.

**Lần gọi với `ZM999`: vòng `while` kết thúc thế nào? Vì sao vẫn thêm vào và trả `True`?** Vòng lặp chạy hết đến khi `prev.next is None`, không có `break` (vì không tìm thấy). Mã không có nhánh nào xử lý "không tìm thấy": sau vòng lặp luôn chạy `add_first(code)` và `return True` vô điều kiện. Vì vậy `ZM999` (bài không có) được thêm vào đầu danh sách và hàm báo thành công. Cần dừng sớm và `return False` khi không tìm thấy.

**Vì sao `ZM005` không xuất hiện khi duyệt từ `head`, dù `add_last` đã chạy?** `add_last` nối vào `tail.next` rồi cập nhật `tail`. Nhưng `tail` đang trỏ tới node ZM004 cũ **đã bị gỡ khỏi chuỗi** (lỗi ở lần gọi thứ hai, không đặt lại `tail`). Nên ZM005 được nối vào đuôi của một node không còn thuộc chuỗi: nó tồn tại và được tính vào `size` (số bài là 9) nhưng không với tới được khi duyệt từ `head`.

**Vì sao gọi trên danh sách rỗng báo `AttributeError`?** Danh sách rỗng có `head = None`, nên `prev = playlist.head` là `None`, và `prev.next` trong điều kiện `while` truy cập thuộc tính của `None`: `AttributeError: 'NoneType' object has no attribute 'next'`. Phải kiểm tra `head is None` trước khi duyệt.

## 3. Các trường hợp `play_now` phải kiểm tra, theo thứ tự

| Thứ tự | Trường hợp | Việc làm | Trả về |
|---|---|---|---|
| 1 | Danh sách rỗng (`head is None`) | Dừng ngay, không truy cập `head.next` | `False` |
| 2 | Bài đã ở đầu (`head.value == code`) | Không làm gì (vòng tìm không xét tới `head`) | `True` |
| 3 | Duyệt tìm node đứng trước bài cần chuyển (`prev`); duyệt hết mà không thấy | Giữ nguyên danh sách | `False` |
| 4 | Tìm thấy ở giữa | Nối `prev.next = node.next` rồi đưa `node` lên đầu | `True` |
| 5 | Tìm thấy ở cuối (`node is tail`) | Như trường hợp 4, và thêm `tail = prev` | `True` |

Thứ tự này tránh mọi lỗi của bản cũ: kiểm tra rỗng trước (không `AttributeError`), kiểm tra `head` riêng (không trùng bài), dừng sớm khi không thấy (không thêm bài lạ), và cập nhật `tail` khi gỡ node cuối (không mất bài thêm sau).

## 4. Bản sửa chạy qua từng bước

Cùng kịch bản của đề, bản mới cho kết quả sau mỗi bước (đã chạy thật):

| Bước | Chuỗi từ `head` | `tail` | `size` |
|---|---|---|---|
| Ban đầu | ZM001 → ZM002 → ZM003 → ZM004 | ZM004 | 4 |
| `play_now(ZM003)` → `True` | ZM003 → ZM001 → ZM002 → ZM004 | ZM004 | 4 |
| `play_now(ZM004)` → `True` | ZM004 → ZM003 → ZM001 → ZM002 | **ZM002** | 4 |
| `play_now(ZM004)` lần nữa → `True` | (không đổi) | ZM002 | 4 |
| `play_now(ZM999)` → `False` | (không đổi) | ZM002 | 4 |
| `add_last(ZM005)` | ZM004 → ZM003 → ZM001 → ZM002 → ZM005 | ZM005 | 5 |

`python phat_ngay.py` in đúng cả 8 dòng của đề, trong đó dòng cuối `Phát ngay trên danh sách mới: False`.

## 5. Big-O thời gian

`play_now` có thời gian **O(n)**. Phần quyết định chi phí là **vòng `while` tìm node đứng trước** bài cần chuyển: danh sách liên kết đơn không truy cập thẳng theo vị trí được, phải đi từ `head` qua từng node, trường hợp xấu nhất (bài ở cuối hoặc không có) duyệt hết n - 1 node. Sau khi đã có `prev`, việc gỡ node, cập nhật `tail`, và đưa lên đầu chỉ là vài phép gán liên kết, **O(1)**.

- Trường hợp tốt nhất: O(1), khi danh sách rỗng hoặc bài đã ở đầu.
- Bộ nhớ phụ: **O(1)**, vì không tạo node mới hay list nào (chỉ biến `prev` và `node`).

## 6. Kiểm tra bằng thực nghiệm

`test_phat_ngay.py` có 5 test: bài ở giữa, bài ở cuối (kiểm tra `tail` lùi về bài trước và `add_last` sau đó vẫn hiện ra), bài đã ở đầu (đồng nhất node `head`), bài không có và danh sách rỗng, và một test ngẫu nhiên so với mô hình list với độ dài 1 đến 8 (400 thao tác mỗi độ dài). Mỗi bước test ngẫu nhiên kiểm tra thêm: số node đếm được từ `head` đúng bằng `size`, `tail` đúng là node cuối của chuỗi và `tail.next` là `None`. (List Python chỉ dùng trong test để đối chiếu, không dùng để lưu bài trong `Playlist` hay `play_now`.)
