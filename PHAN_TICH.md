# Phân tích và thiết kế: Xem tiếp FPT Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không cần nhập thêm | In chuỗi danh sách dạng A -> B -> None và dòng Có <n> chương trình | Khi danh sách rỗng in None và Có 0 chương trình |
| 2 | raw_title (kiểu str) | In Đang xem: <tên>.; nếu danh sách vượt quá 5 chương trình thì in thêm Đã bỏ chương trình cũ nhất: <tên>. | Tên rỗng, toàn khoảng trắng hoặc dài hơn 40 ký tự in Lỗi: Tên chương trình phải có từ 1 đến 40 ký tự; mở lại chương trình đã có thì không tạo bản trùng |
| 3 | Không cần nhập thêm | In Tiếp tục xem: <tên chương trình ở head> | Khi danh sách đang trống in Danh sách xem tiếp đang trống. |
| 4 | raw_title (kiểu str) | In Đã xem xong <tên>. và xóa chương trình khỏi danh sách | Tên sai độ dài in Lỗi: Tên chương trình phải có từ 1 đến 40 ký tự; tên không có trong danh sách in Lỗi: Không có <tên> trong danh sách xem tiếp |
| Menu | choice (kiểu str) | Chạy chức năng từ 1 đến 4, chọn 5 in Hẹn gặp lại trên FPT Play! rồi kết thúc | Nhập sai (chữ, số ngoài 1-5, Enter trống) in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và hỏi lại |

## 2. Luồng chương trình

1. Gọi make_list() để tạo danh sách liên kết đơn shows gồm 4 chương trình mẫu ban đầu.
2. Chạy vòng lặp vô hạn while True:
   - Gọi show_menu() hiển thị 5 chức năng của ứng dụng.
   - Đọc lựa chọn choice người dùng nhập từ bàn phím.
   - Nếu choice là 1: gọi shows.to_text() in chuỗi các chương trình và gọi shows.count() in tổng số chương trình hiện có.
   - Nếu choice là 2: đọc tên chương trình, gọi watch(shows, raw_title) để chuẩn hóa khoảng trắng bằng check_title; nếu chương trình chưa đứng đầu thì gọi remove xóa bản cũ (nếu có) và gọi add_first đưa lên đầu; nếu count vượt quá 5 thì lấy tên ở tail và gọi remove để loại bỏ rồi in thông báo; nếu dính ValueError thì in Lỗi: kèm thông báo.
   - Nếu choice là 3: gọi next_show(shows) lấy giá trị ở head để in chương trình tiếp tục xem, nếu None thì báo danh sách trống.
   - Nếu choice là 4: đọc tên chương trình, gọi finish(shows, raw_title) kiểm tra tên và gọi remove để xóa khỏi danh sách; nếu không tìm thấy hoặc sai độ dài thì bắt ValueError và in lỗi.
   - Nếu choice là 5: in lời chào tạm biệt và dùng break thoát khỏi vòng lặp.
   - Trường hợp khác: báo lựa chọn không hợp lệ và lặp lại menu.

## 3. Sơ đồ head, tail

1. Mở lại chương trình đang ở cuối (ví dụ danh sách đang là A -> B -> C -> None, mở lại C):
   - Trước khi mở lại:
     head -> [A] -> [B] -> [C] -> None (tail trỏ tại C)
   - Bước gỡ node C ở cuối: con trỏ tail lùi về node đứng trước là B:
     head -> [A] -> [B] -> None (tail trỏ tại B)
   - Bước chèn C lên đầu bằng add_first:
     head -> [C] -> [A] -> [B] -> None (tail vẫn trỏ tại B)

2. Mở chương trình thứ sáu F khi danh sách đã đủ 5 chương trình (E -> D -> C -> B -> A -> None):
   - Trước khi mở F:
     head -> [E] -> [D] -> [C] -> [B] -> [A] -> None (tail trỏ tại A)
   - Sau khi add_first(F), danh sách tạm có 6 node:
     head -> [F] -> [E] -> [D] -> [C] -> [B] -> [A] -> None (tail vẫn ở A)
   - Gỡ bỏ node cũ nhất ở cuối (A) và cập nhật lại tail lùi về B:
     head -> [F] -> [E] -> [D] -> [C] -> [B] -> None (tail trỏ tại B)

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| add_first | Danh sách rỗng | head là None, tail là None | head và tail cùng trỏ tới node mới vừa thêm |
| add_first | Danh sách đã có phần tử | head trỏ node cũ, tail trỏ node cuối | head trỏ node mới, node mới trỏ tới head cũ, tail giữ nguyên |
| remove | Danh sách rỗng | head là None, tail là None | Trả về False, danh sách không đổi |
| remove | Danh sách chỉ có 1 node và xóa trúng | head và tail cùng trỏ node duy nhất | Trả về True, cả head và tail cùng trở về None |
| remove | Xóa trúng node đầu (head) | head trỏ node đầu trong danh sách từ 2 node trở lên | Trả về True, head dời sang node thứ hai, tail giữ nguyên |
| remove | Xóa trúng node cuối (tail) | tail trỏ node cuối trong danh sách từ 2 node trở lên | Trả về True, node kế cuối trỏ tới None và tail lùi về node kế cuối |
| remove | Không tìm thấy giá trị cần xóa | Duyệt hết từ head tới tail không khớp | Trả về False, head và tail giữ nguyên |

## 5. Big-O

- Với n là số chương trình hiện có trong danh sách xem tiếp (tối đa bằng 5):
  - add_first và add_last chạy trong O(1) vì thao tác trực tiếp qua con trỏ head và tail.
  - count, find và remove chạy trong O(n) vì phải duyệt tuần tự từ head để đếm hoặc tìm node đứng trước node cần xóa.
  - Hàm watch(shows, text) có độ phức tạp thời gian là O(n) theo tổng quát vì bên trong có gọi remove để tìm và xóa bản trùng, gọi count để đếm số lượng và gọi remove ở tail nếu vượt giới hạn. Trong thực tế nghiệp vụ của ứng dụng, n bị chặn tối đa ở mức hằng số 5 nên thời gian chạy gần như tức thì O(1).