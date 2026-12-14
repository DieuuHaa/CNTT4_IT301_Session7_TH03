# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| `1. Xem danh sách đơn` | Không cần nhập thêm | In từng dòng `<i>. <mã> \| <trạng thái> \| <tiền>` (định dạng `120.000đ`), cuối cùng `Tổng: <n> đơn` | Danh sách rỗng → in `Chưa có đơn nào.` |
| `2. Nhận đơn` | `code` (`str`), `amount_text` (`str` hoặc `int`) | Thêm `[code, "MOI", amount]` vào cuối `orders`; in `Đã nhận đơn <MÃ> (<tiền>).` | Mã sau `strip().upper()` không đúng dạng `PC` + 4 chữ số → `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`; tiền không phải số nguyên dương (`0`, âm, chữ, số thực, `bool`) → `Lỗi: Số tiền phải là số nguyên dương` |
| `3. Hủy đơn` | `code` (`str`) | Chuyển mọi đơn trùng mã đang `"MOI"` sang `"HUY"`; in `Đã hủy <k> đơn.` | Không có đơn nào mang mã đó đang ở trạng thái `"MOI"` (kể cả đã `"HUY"` sẵn hoặc không tồn tại) → `Lỗi: Không có đơn <MÃ> đang chờ` |
| `4.1. Bỏ đơn hủy` | Chọn `1` trong menu phụ (`str`) | Dồn `"MOI"` lên đầu rồi cắt đuôi `del orders[kept:]`; in `Đã bỏ <x> đơn hủy. Còn <n> đơn.` | Danh sách rỗng hoặc không có đơn `"HUY"` → bỏ `0` đơn, giữ nguyên danh sách |
| `4.2. Gộp đơn trùng liền nhau` | Chọn `2` trong menu phụ (`str`) | Giữ đơn đầu tiên của mỗi nhóm mã trùng liên tiếp tại chỗ; in `Đã gộp <x> đơn trùng. Còn <n> đơn.` | Các đơn cùng mã nhưng không đứng liền nhau (ví dụ `A, B, A`) không bị gộp; list rỗng trả `0` |
| `4.3. Đảo thứ tự` | Chọn `3` trong menu phụ (`str`) | Đảo ngược tại chỗ bằng hai chỉ số từ hai đầu; in `Đã đảo thứ tự danh sách.` | List rỗng hoặc 1 phần tử → giữ nguyên không lỗi |
| `5. Thoát` / chọn sai | `choice` (`str`) | Nhập `5` → `Đã chốt danh sách đơn. Tạm biệt!` rồi thoát vòng lặp | Menu phụ nhập khác `1-3` → `Lựa chọn không hợp lệ.`; menu chính nhập khác `1-5` → `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `orders = make_orders()` gồm 9 đơn mẫu (có đơn `"HUY"` và các đơn trùng mã liền nhau như `PC1003`, `PC1005`).
2. Vòng lặp `while True`: gọi `show_menu()` và đọc lựa chọn `choice`.
3. Thực thi nhánh tương ứng trong khối `try ... except ValueError as err`:
   - Nhánh `1`: gọi `show_orders(orders)`.
   - Nhánh `2`: đọc đủ cả `code` và `amount_text` rồi gọi `add_order(orders, code, amount_text)`.
   - Nhánh `3`: đọc `code`, gọi `cancel_order(orders, code)`.
   - Nhánh `4`: gọi `clean_menu(orders)` hiển thị 3 thao tác dọn (`drop_cancelled`, `merge_duplicates`, `reverse_in_place`) và chạy đúng 1 lần theo lựa chọn phụ.
   - Nhánh `5`: in lời chào và `break`.
4. Mọi ngoại lệ `ValueError` từ tầng nghiệp vụ được bắt tại `main()` và in chuẩn `Lỗi: <thông báo>`.
5. Các hàm `compact`, `drop_cancelled`, `merge_duplicates`, `reverse_in_place` đều xử lý **tại chỗ** bằng kỹ thuật hai chỉ số trong 1 lượt duyệt, không tạo list mới và không dùng `pop`/`remove`/`insert` trong vòng lặp.

## 3. Chạy tay compact

Xét `SAMPLE` ban đầu (9 đơn):
`[PC1001(MOI), PC1002(HUY), PC1003(MOI), PC1003(MOI), PC1004(HUY), PC1005(MOI), PC1005(MOI), PC1005(MOI), PC1006(MOI)]`.

Quy ước: `write` bắt đầu từ `0`. Khi gặp đơn `"MOI"` ở `read`: nếu `read != write` thì hoán đổi `orders[write], orders[read] = orders[read], orders[write]` (tính `2` lần gán phần tử vào list), sau đó tăng `write += 1`.

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
| --- | --- | --- | --- |
| `0` (`PC1001`, MOI) | `0 → 1` | `[PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` | `0` |
| `1` (`PC1002`, HUY) | `1` | `[PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` | `0` |
| `2` (`PC1003`, MOI) | `1 → 2` | `[PC1001, PC1003, PC1002, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` | `2` |
| `3` (`PC1003`, MOI) | `2 → 3` | `[PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006]` | `4` |
| `4` (`PC1004`, HUY) | `3` | `[PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006]` | `4` |
| `5` (`PC1005`, MOI) | `3 → 4` | `[PC1001, PC1003, PC1003, PC1005, PC1004, PC1002, PC1005, PC1005, PC1006]` | `6` |
| `6` (`PC1005`, MOI) | `4 → 5` | `[PC1001, PC1003, PC1003, PC1005, PC1005, PC1002, PC1004, PC1005, PC1006]` | `8` |
| `7` (`PC1005`, MOI) | `5 → 6` | `[PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1004, PC1002, PC1006]` | `10` |
| `8` (`PC1006`, MOI) | `6 → 7` | `[PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004]` | `12` |

Kết thúc `compact(orders)` trả về `(7, 12)`: 7 đơn `"MOI"` ở đầu giữ nguyên thứ tự gốc, 2 đơn `"HUY"` (`PC1002`, `PC1004`) dồn về cuối, và `drop_cancelled` chỉ cần cắt đuôi một lần `del orders[7:]`.

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
| --- | --- | --- |
| `remove` trong vòng lặp | Mỗi lần xóa 1 đơn ở vị trí `i`, Python phải dịch trái `n - 1 - i` tham chiếu phía sau; với `n = 200.000` (100.000 đơn hủy xen kẽ), tổng số lượt dịch lên tới hàng tỷ (`≈ n² / 4 ≈ 10^10` phép dịch), ngoài ra duyệt xuôi còn dễ bỏ sót phần tử đứng ngay sau phần tử vừa xóa | $O(n^2)$ thời gian, $O(1)$ bộ nhớ phụ |
| Dồn tại chỗ | Chỉ 1 lượt duyệt hai con trỏ (`read`, `write`), tối đa `n` lần hoán đổi/chép phần tử rồi cắt đuôi `del orders[kept:]` một lần duy nhất; kiểm thử 200.000 đơn trong `kiem_tra.py` hoàn thành dưới 2 giây | $O(n)$ thời gian, $O(1)$ bộ nhớ phụ |
