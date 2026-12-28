# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng               | Dữ liệu nhập (kiểu)                                                    | Kết quả in ra khi hợp lệ                                                                                                                       | Thông báo trong các bẫy                                                                             |
| ------------------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| 1.1. Xem theo giờ chiếu | Lựa chọn kiểu chuỗi: `"1"` hoặc `"2"`                             | In danh sách suất chiếu theo giờ tăng dần. Nếu cùng giờ thì mã suất tăng dần. Cuối danh sách in số lượt Bubble Sort đã chạy. | Lựa chọn khác 1 hoặc 2: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`                  |
| 1.2. Xem theo ghế trống | Lựa chọn kiểu chuỗi: `"1"` hoặc `"2"`                             | In danh sách theo số ghế trống giảm dần. Nếu bằng nhau thì mã suất tăng dần. Suất có 0 ghế in `Hết vé`.                        | Lựa chọn khác 1 hoặc 2: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`                  |
| 2. Thêm suất chiếu     | Mã suất (str), tên phim (str), giờ chiếu (str), số ghế trống (int) | Thêm suất mới vào cuối danh sách gốc. In `Đã thêm suất S6`.                                                                           | Giờ sai định dạng hoặc ngoài khoảng: `Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59` |
| 2. Thêm suất chiếu     | Mã suất (str)                                                            | Thêm nếu mã không rỗng và chưa tồn tại (không phân biệt hoa thường).                                                                 | `Mã suất trống hoặc đã có: <mã>`                                                              |
| 2. Thêm suất chiếu     | Tên phim (str)                                                            | Thêm nếu tên phim không rỗng sau khi loại bỏ khoảng trắng.                                                                                | `Tên phim không được để trống`                                                                |
| 2. Thêm suất chiếu     | Số ghế trống (int)                                                      | Thêm nếu số ghế từ 0 đến 200.                                                                                                               | `Số ghế phải là số nguyên từ 0 đến 200`                                                      |
| 3. Đặt vé              | Mã suất (str), số vé (int) từ 1 đến 10                              | Nếu mã tồn tại và đủ ghế, giảm số ghế trống tương ứng với số vé đặt.                                                           | Số vé sai: `Số vé phải từ 1 đến 10`                                                           |
| 3. Đặt vé              | Mã suất (str), số vé (int)                                             | Nếu suất còn đủ ghế, cập nhật số ghế mới.                                                                                               | Không đủ ghế: `Suất <mã> chỉ còn <k> ghế`                                                    |
| 3. Đặt vé              | Mã suất (str)                                                            | Tìm suất không phân biệt chữ hoa, chữ thường.                                                                                             | Không tìm thấy: `Không có suất <mã>`                                                           |
| 4. Thoát                 | Lựa chọn kiểu chuỗi: `"4"`                                           | Kết thúc chương trình.                                                                                                                        | Không có.                                                                                             |

2. Luồng chương trình (cả menu phụ)

### 2.1. Khởi tạo chương trình

1. Gọi `make_shows()` để tạo danh sách 5 suất chiếu ban đầu
2. Mỗi suất chiếu gồm:
   - Mã suất
   - Tên phim
   - Giờ chiếu
   - Số ghế trống
3. Hiển thị menu chính

### 2.2. Chức năng 1 – Xem suất chiếu

1. Hiển thị menu phụ:
   - 1. Theo giờ chiếu
   - 2. Theo ghế trống
2. Nhập lựa chọn.
3. Nếu chọn 1:
   - Tạo bản sao danh sách gốc
   - Sử dụng Bubble Sort có cờ dừng sớm
   - Sắp xếp giờ tăng dần
   - Nếu giờ bằng nhau, sắp xếp mã suất tăng dần
4. Nếu chọn 2:
   - Tạo bản sao danh sách gốc
   - Sử dụng Bubble Sort có cờ dừng sớm
   - Sắp xếp ghế trống giảm dần
   - Nếu số ghế bằng nhau, sắp xếp mã suất tăng dần
5. Nếu lựa chọn không phải 1 hoặc 2:
   - In `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`
   - Quay lại menu chính.
6. In danh sách sau khi sắp xếp:
   - Nếu ghế trống bằng 0, in `Hết vé`.
   - Ngược lại, in số ghế trống.
7. In số lượt Bubble Sort đã thực hiện.
8. Quay lại menu chính.

**Lưu ý:** Chỉ sắp xếp trên bản sao danh sách. Không thay đổi danh sách gốc để đảm bảo thứ tự nhập ban đầu được giữ nguyên.

### 2.3. Chức năng 2 – Thêm suất chiếu

1. Nhập mã suất.
2. Loại bỏ khoảng trắng ở đầu và cuối mã.
3. Kiểm tra mã không được rỗng và không được trùng (không phân biệt hoa thường).
4. Nhập tên phim.
5. Kiểm tra tên phim không được để trống.
6. Nhập giờ chiếu.
7. Kiểm tra:
   - Đúng định dạng `HH:MM`.
   - Giờ từ 08 đến 23.
   - Phút từ 00 đến 59.
   - Nếu giờ là 23 thì phút vẫn phải từ 00 đến 59.
8. Nhập số ghế trống.
9. Kiểm tra số ghế là số nguyên từ 0 đến 200.
10. Nếu tất cả dữ liệu hợp lệ:
    - Tạo suất chiếu mới
    - Thêm vào cuối danh sách gốc
    - In thông báo thêm thành công
11. Nếu có dữ liệu sai:
    - In thông báo lỗi tương ứng
    - Không thêm suất chiếu
12. Quay lại menu chính

### 2.4. Chức năng 3 – Đặt vé

1. Nhập mã suất cần đặt.
2. Tìm suất chiếu theo mã, không phân biệt chữ hoa và chữ thường.
3. Nếu không tìm thấy, in `Không có suất <mã>`
4. Nếu tìm thấy:
   - Nhập số vé muốn đặt
   - Kiểm tra số vé là số nguyên từ 1 đến 10
5. Kiểm tra số ghế trống:
   - Nếu số vé lớn hơn số ghế trống, in `Suất <mã> chỉ còn <k> ghế`
   - Không thay đổi số ghế
6. Nếu đủ ghế:
   - Trừ số vé đã đặt khỏi số ghế trống.
   - Cập nhật lại suất chiếu.
7. Quay lại menu chính

### 2.5. Chức năng 4 – Thoát

- Kết thúc vòng lặp menu chính
- Kết thúc chương trình

## 3. Hàm so sánh cho hai cách xếp

Sử dụng hàm kiểm tra suất chiếu `a` có đứng trước suất chiếu `b` hay không

### 3.1. Sắp xếp theo giờ chiếu

Điều kiện ưu tiên:

1. Giờ chiếu sớm hơn đứng trước.
2. Nếu giờ chiếu bằng nhau, mã suất theo thứ tự chữ cái tăng dần

Mã giả:

```text
comes_before_time(a, b):
    nếu giờ của a < giờ của b:
        trả về True

    nếu giờ của a > giờ của b:
        trả về False

    nếu giờ bằng nhau:
        so sánh mã a và mã b sau khi chuyển về chữ hoa
        trả về kết quả mã a nhỏ hơn mã b
```

Ví dụ:

- S2 – 09:15 đứng trước S4 – 10:45
- Nếu S1 và S5 cùng giờ 19:30 thì S1 đứng trước S5

### 3.2. Sắp xếp theo ghế trống

Điều kiện ưu tiên:

1. Số ghế trống nhiều hơn đứng trước.
2. Nếu số ghế bằng nhau, mã suất theo thứ tự chữ cái tăng dần.

Mã giả:

```text
comes_before_seats(a, b):
    nếu số ghế của a > số ghế của b:
        trả về True

    nếu số ghế của a < số ghế của b:
        trả về False

    nếu số ghế bằng nhau:
        so sánh mã a và mã b sau khi chuyển về chữ hoa
        trả về kết quả mã a nhỏ hơn mã b
```

Ví dụ:

- S2 có 120 ghế đứng trước S1 có 42 ghế
- S1 và S5 cùng có 42 ghế thì S1 đứng trước S5

### 3.3. Ý nghĩa của hàm so sánh

Hai hàm so sánh giúp tách biệt điều kiện sắp xếp khỏi thuật toán Bubble Sort

Bubble Sort chỉ cần biết hai suất chiếu có đúng thứ tự hay chưa:

- Nếu `comes_before(a, b)` trả về True: giữ nguyên
- Nếu trả về False: đổi chỗ hai suất.

Nhờ đó có thể sử dụng chung một thuật toán Bubble Sort cho cả hai cách xếp.

## 4. Bubble Sort có cờ: giải thuật, lưu đồ, chạy tay

### 4.1. Ý tưởng thuật toán

Bubble Sort là thuật toán sắp xếp bằng cách so sánh hai phần tử đứng cạnh nhau.

- Nếu hai phần tử chưa đúng thứ tự thì đổi chỗ.
- Nếu đã đúng thứ tự thì giữ nguyên.
- Sau mỗi lượt, phần tử lớn nhất hoặc nhỏ nhất theo tiêu chí sắp xếp sẽ dần đi về cuối danh sách.

**Cờ dừng sớm (swapped):**

- Ban đầu mỗi lượt đặt `swapped = False`
- Khi có đổi chỗ, đặt `swapped = True`
- Kết thúc một lượt:
  - Nếu `swapped = False`: danh sách đã được sắp xếp, dừng thuật toán
  - Nếu `swapped = True`: tiếp tục lượt tiếp theo

Nhờ cờ dừng sớm, danh sách đã có thứ tự chỉ cần chạy một lượt để xác nhận và dừng

### 4.2. Mã giả Bubble Sort có cờ

```text
bubble_sort(shows, comes_before):
    n = số phần tử trong shows
    passes = 0

    lặp i từ 0 đến n - 2:
        swapped = False
        passes = passes + 1

        lặp j từ 0 đến n - i - 2:
            nếu comes_before(shows[j], shows[j + 1]) là False:
                hoán đổi shows[j] và shows[j + 1]
                swapped = True

        nếu swapped là False:
            dừng vòng lặp

    trả về shows và passes
```

**Lưu ý khi triển khai:**

- Dùng `copy()` để tạo bản sao danh sách trước khi sắp xếp.
- Không dùng `sort()` hoặc `sorted()`.
- Không sắp xếp trực tiếp danh sách gốc.
- `passes` là số lượt đã thực hiện, bao gồm cả lượt cuối không có hoán đổi.
- Với danh sách rỗng hoặc chỉ có một phần tử, có thể quy ước số lượt bằng 0 vì không cần thực hiện lượt so sánh nào.

### 4.3. Lưu đồ thuật toán

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Khởi tạo passes = 0]
    B --> C[Đặt swapped = False]
    C --> D[Tăng passes lên 1]
    D --> E[So sánh hai phần tử kề nhau]
    E --> F{Đã đúng thứ tự?}
    F -- Không --> G[Hoán đổi hai phần tử]
    G --> H[Đặt swapped = True]
    F -- Có --> I{Còn cặp cần so sánh?}
    H --> I
    I -- Có --> E
    I -- Không --> J{swapped = False?}
    J -- Có --> K([Kết thúc])
    J -- Không --> L{Còn lượt tiếp theo?}
    L -- Có --> C
    L -- Không --> K
```

### 4.4. Chạy tay Bubble Sort theo giờ trên 5 suất mẫu

**Danh sách ban đầu:**

Giả sử `make_shows()` trả về thứ tự nhập:

| Mã suất | Giờ chiếu | Ghế trống |
| --------- | ----------- | ----------: |
| S1        | 19:30       |          42 |
| S2        | 09:15       |         120 |
| S3        | 14:00       |           5 |
| S4        | 10:45       |           0 |
| S5        | 21:50       |          42 |

Tiêu chí: giờ chiếu tăng dần, nếu giờ bằng nhau thì mã suất tăng dần

**Lượt 1:**

Danh sách ban đầu:

`[S1, S2, S3, S4, S5]`

- So sánh S1 (19:30) và S2 (09:15): đổi chỗ
- So sánh S1 (19:30) và S3 (14:00): đổi chỗ
- So sánh S1 (19:30) và S4 (10:45): đổi chỗ
- So sánh S1 (19:30) và S5 (21:50): giữ nguyên

Kết quả:

`[S2, S3, S4, S1, S5]`

`swapped = True`

**Lượt 2:**

Danh sách đầu lượt:

`[S2, S3, S4, S1, S5]`

- So sánh S2 (09:15) và S3 (14:00): giữ nguyên
- So sánh S3 (14:00) và S4 (10:45): đổi chỗ
- So sánh S3 (14:00) và S1 (19:30): giữ nguyên
- So sánh S1 (19:30) và S5 (21:50): giữ nguyên

Kết quả:

`[S2, S4, S3, S1, S5]`

`swapped = True`

**Lượt 3:**

Danh sách đầu lượt:

`[S2, S4, S3, S1, S5]`

- S2 (09:15) và S4 (10:45): đúng thứ tự
- S4 (10:45) và S3 (14:00): đúng thứ tự
- S3 (14:00) và S1 (19:30): đúng thứ tự
- S1 (19:30) và S5 (21:50): đúng thứ tự

Không có phần tử nào bị đổi chỗ

Kết quả:

`[S2, S4, S3, S1, S5]`

`swapped = False`

Thuật toán dừng.

### 4.5. Bảng tổng hợp các lượt chạy

| Lượt    | Danh sách sau lượt chạy | swapped | Tiếp tục? |
| --------- | --------------------------- | ------- | ----------- |
| Ban đầu | S1, S2, S3, S4, S5          | -       | Có         |
| 1         | S2, S3, S4, S1, S5          | True    | Có         |
| 2         | S2, S4, S3, S1, S5          | True    | Có         |
| 3         | S2, S4, S3, S1, S5          | False   | Dừng       |

**Kết quả cuối cùng:**

```text
S2 | 09:15 | Lật Mặt 8 | 120 ghế trống
S4 | 10:45 | Hoạt hình Tí Hon | Hết vé
S3 | 14:00 | Mắt Biếc 2 | 5 ghế trống
S1 | 19:30 | Mắt Biếc 2 | 42 ghế trống
S5 | 21:50 | Lật Mặt 8 | 42 ghế trống

(xếp xong sau 3 lượt)
```

### 4.6. Vì sao lượt cuối không đổi chỗ nhưng vẫn phải chạy?

Lượt cuối là lượt kiểm tra để xác nhận toàn bộ danh sách đã đúng thứ tự.

Ở lượt 2, dù phần lớn phần tử đã đúng vị trí nhưng vẫn còn cặp S3 và S4 chưa đúng thứ tự. Vì vậy `swapped = True` và thuật toán phải chạy tiếp.

Ở lượt 3, tất cả các cặp liền kề đều đã đúng thứ tự. Tuy nhiên, thuật toán chỉ biết điều này sau khi kiểm tra các cặp trong lượt 3.

Do không có lần đổi chỗ nào nên `swapped = False`. Khi đó thuật toán mới kết luận danh sách đã được sắp xếp hoàn chỉnh và dừng.

**Đây là lý do lượt cuối không đổi chỗ nhưng vẫn được tính là một lượt chạy.**

### 4.7. Kiểm tra hai trường hợp quan trọng của cờ dừng sớm

**Trường hợp 1 – Danh sách đã được sắp xếp:**

```text
[S2, S4, S3, S1, S5]
```

- Lượt 1: kiểm tra tất cả các cặp
- Không có đổi chỗ
- `swapped = False`
- Dừng sau 1 lượt

**Trường hợp 2 – Danh sách chỉ lệch một cặp kề nhau:**

Ví dụ:

```text
[S2, S3, S4, S1, S5]
```

Giả sử S3 và S4 đang bị đảo vị trí

- Lượt 1: phát hiện và đổi chỗ S3, S4; `swapped = True`
- Lượt 2: kiểm tra lại toàn bộ các cặp; không đổi chỗ; `swapped = False`
- Dừng sau 2 lượt

Điều này đáp ứng yêu cầu theo dõi lịch chiếu thường chỉ lệch một hoặc hai suất

## 5. Kết luận thiết kế

- Sử dụng danh sách để quản lý các suất chiếu
- Sử dụng Bubble Sort có cờ dừng sớm để sắp xếp
- Sử dụng hai hàm so sánh riêng cho hai tiêu chí: giờ chiếu và ghế trống.
- Sử dụng bản sao danh sách để đảm bảo không thay đổi thứ tự nhập ban đầu
- Kiểm tra dữ liệu đầu vào trước khi thêm suất hoặc đặt vé
- Chỉ cập nhật số ghế khi thao tác đặt vé hợp lệ
- Số lượt chạy được tính chính xác, bao gồm cả lượt cuối không có hoán đổi

**Độ phức tạp thuật toán:**

| Trường hợp                  | Thời gian |
| ------------------------------ | ---------- |
| Tốt nhất (đã sắp xếp)    | O(n)       |
| Trung bình                    | O(n²)     |
| Xấu nhất                     | O(n²)     |
| Bộ nhớ phụ của Bubble Sort | O(1)       |

Nếu tính cả bản sao danh sách để bảo vệ dữ liệu gốc thì cần thêm O(n) bộ nhớ
