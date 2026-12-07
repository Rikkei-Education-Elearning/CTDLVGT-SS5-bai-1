# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Input | Output thường | Xử lý dữ liệu sai |
|---|---|---|---|
| 1.1 Kiểm tra một mã | Chuỗi mã | Mã đã chuẩn hóa và thông báo hợp lệ | Sai cấu trúc: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`; sai checksum: thông báo mã sai chữ số kiểm tra |
| 1.2 Tính chữ số kiểm tra | 9 chữ số đầu | `Mã đầy đủ: JT<10 chữ số>` | Không đủ 9 chữ số hoặc có ký tự khác số: `Lỗi: Cần đúng 9 chữ số` |
| 2. Nhận đơn | Mã và tên người nhận | Thêm đơn vào danh sách, in mã, tên và tổng số đơn | Mã sai dạng, sai checksum, trùng mã hoặc tên rỗng đều báo `Lỗi: ...`; danh sách không đổi |
| 3. Kiểm tra lô | Các mã ngăn bởi dấu phẩy | In số mã hợp lệ trên tổng số mã | Các mã sai được liệt kê theo đúng thứ tự nhập; lô rỗng không in dòng `Mã sai` |
| 4. Xem đơn | Không có | In số thứ tự, mã và người nhận của từng đơn | Không có đơn thì không có dòng chi tiết |
| 5. Thoát | Lựa chọn 5 | In lời chào kết thúc | — |

Menu phụ nhập lựa chọn ngoài 1–2 in `Lựa chọn không hợp lệ.`. Menu chính ngoài 1–5 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`. Các lỗi nhập liệu không làm dừng chương trình.

## 2. Luồng chương trình

1. Tạo danh sách đơn ban đầu bằng `make_parcels()`.
2. Lặp hiển thị menu chính và đọc lựa chọn.
3. Gọi chức năng tương ứng: menu kiểm tra mã, nhận đơn, lọc lô, xem đơn; lựa chọn 5 kết thúc vòng lặp.
4. Mỗi nghiệp vụ nằm trong hàm riêng, nhận dữ liệu qua tham số và trả kết quả hoặc ném `ValueError`; chỉ lớp giao diện gọi `input()` và `print()`.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `clean(text)` | Chuỗi rỗng trả `""` | Xét ký tự đầu; bỏ nếu là dấu cách/gạch ngang, nếu không thì ghép dạng hoa với kết quả của phần đuôi | Mỗi lời gọi bỏ một ký tự đầu nên độ dài giảm 1 |
| `luhn_sum(digits, double)` | Chuỗi rỗng trả 0 | Lấy chữ số cuối, áp dụng phép nhân đôi nếu cần, rồi cộng kết quả cho phần chuỗi còn lại với cờ đảo | Mỗi lời gọi bỏ chữ số cuối |
| `invalid_codes(codes)` | Danh sách rỗng trả `[]` | Kiểm tra mã đầu, đệ quy trên phần còn lại, rồi giữ/bỏ mã đầu | Mỗi lời gọi bỏ một phần tử |

### Chạy tay `luhn_sum("8402193752", False)`

Đọc từ phải sang trái; chữ số cuối không nhân đôi, sau đó luân phiên nhân đôi.

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---:|---:|:---:|---:|
| 1 | 2 | Không | 2 |
| 2 | 5 | Có | 1 |
| 3 | 7 | Không | 7 |
| 4 | 3 | Có | 6 |
| 5 | 9 | Không | 9 |
| 6 | 1 | Có | 2 |
| 7 | 2 | Không | 2 |
| 8 | 4 | Có | 8 |
| 9 | 8 | Không | 8 |
| 10 | 0 | Có | 0 |
| **Tổng** | | | **45** |

Lưu ý: mô tả ví dụ trong đề ghi tổng 40, nhưng theo đúng thuật toán Luhn và chuỗi `8402193752`, tổng là **45**. Vì vậy chuỗi này không đạt checksum khi kiểm tra theo Luhn chuẩn. Nếu áp dụng dãy chữ số theo chiều được nêu và bắt đầu nhân đôi chữ số thứ hai từ phải, tổng là 45; ví dụ tổng 40 có vẻ không khớp dữ liệu.

## 4. Chi phí sao chép chuỗi khi cắt `text[1:]`

Với chuỗi dài `n`, mỗi lần cắt tạo bản sao có độ dài lần lượt gần `n, n-1, ..., 1`. Tổng số ký tự phải sao chép là `n(n+1)/2`, nên tổng chi phí thời gian và dữ liệu sao chép là **O(n²)**, dù số tầng đệ quy chỉ là O(n). Với các danh sách, phần lát `codes[1:]` cũng tạo bản sao và có chi phí tổng O(m²) cho m mã.
