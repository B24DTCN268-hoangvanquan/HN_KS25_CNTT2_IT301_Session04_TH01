# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch sử và điểm | Không nhập thêm (đọc danh sách hóa đơn `list[int]`) | Từng dòng `i. <tiền>` và `Điểm: <p> - Hạng: <hạng>` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 2. Thêm hóa đơn | Chuỗi số tiền (`str`), số nguyên từ `1000` đến `5000000` | `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.` | Sai số tiền / ngoài khoảng: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000` |
| 3. Đếm hóa đơn lớn | Chuỗi ngưỡng (`str`), số nguyên dương (`> 0`) | `Có <k> hóa đơn từ <ngưỡng> trở lên.` | Ngưỡng không hợp lệ: `Lỗi: Ngưỡng phải là số nguyên dương` |
| 4. Hóa đơn lớn nhất | Không nhập thêm | `Hóa đơn lớn nhất: <tiền>` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 5. Thoát | Chọn `5` | `Cảm ơn quý khách. Hẹn gặp lại!` | Chọn sai menu (`1-5`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách hóa đơn từ `make_bills()`.
2. Lặp vô hạn hiển thị menu 5 chức năng và đọc lựa chọn (`input()`).
3. Nếu chọn `1`: nếu danh sách rỗng thì in `Chưa có hóa đơn nào.`; nếu có thì in từng hóa đơn kèm số thứ tự, tính tổng điểm bằng `total_points(bills)` và xếp hạng bằng `tier(points)`.
4. Nếu chọn `2`: đọc số tiền, gọi `add_bill(bills, amount_text)`. Nếu hợp lệ thì thêm vào cuối danh sách và in điểm mới; nếu lỗi thì bắt `ValueError` và in thông báo lỗi (danh sách không đổi).
5. Nếu chọn `3`: đọc ngưỡng, kiểm tra số nguyên dương; nếu hợp lệ thì đếm bằng `count_big(bills, threshold)` và in kết quả; nếu sai thì in lỗi ngưỡng.
6. Nếu chọn `4`: gọi `largest(bills)`. Nếu trả về `None` thì in `Chưa có hóa đơn nào.`, ngược lại in `Hóa đơn lớn nhất: <tiền>`.
7. Nếu chọn `5`: in `Cảm ơn quý khách. Hẹn gặp lại!` rồi thoát vòng lặp. Nếu nhập ngoài `1..5` thì in thông báo lỗi menu và hỏi lại.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | `bills` rỗng -> trả về `0` | `(bills[0] // 10000) + total_points(bills[1:])` | Mỗi bước cắt `bills[1:]`, độ dài giảm dần về `0` |
| count_big | `bills` rỗng -> trả về `0` | `(1 if bills[0] >= threshold else 0) + count_big(bills[1:], threshold)` | Danh sách thu nhỏ 1 phần tử sau mỗi lời gọi nên sẽ chạm `[]` |
| largest | `bills` rỗng -> `None`; `len(bills) == 1` -> `bills[0]` | So sánh `bills[0]` với `largest(bills[1:])`, trả về giá trị lớn hơn | Số phần tử giảm dần về `1` hoặc `0` sau hữu hạn bước |

Chuỗi lời gọi của `total_points([45000, 120000, 59000])`:

```text
total_points([45000, 120000, 59000])
-> 4 + total_points([120000, 59000])
   -> 12 + total_points([59000])
      -> 5 + total_points([])
         -> 0
      <- 5 + 0 = 5
   <- 12 + 5 = 17
<- 4 + 17 = 21
```

## 4. Hội viên có 5.000 hóa đơn

Nếu một hội viên có 5.000 hóa đơn, gọi các hàm đệ quy này sẽ bị lỗi RecursionError vượt quá giới hạn độ sâu đệ quy mặc định của Python, thường là 1000 tầng gọi hàm. Ngoài ra, mỗi lần gọi cắt list con bills[1:] cũng tốn thêm thời gian và bộ nhớ vì phải tạo list mới qua từng tầng đệ quy.

