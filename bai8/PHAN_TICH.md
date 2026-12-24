# PHÂN TÍCH VÀ THIẾT KẾ – KIỂM TRA XẾP HẠNG FUTA

## 1. Phân tích lỗi mã nguồn cũ

### 1.1. Chạy tay máy chủ A

Dữ liệu:

```python
dung = [
    ("05:30", 250, "FT101"),
    ("09:15", 250, "FT103"),
    ("10:00", 275, "FT110"),
    ("06:30", 290, "FT108")
]
```

Vòng lặp cũ:

`for k in range(len(ranking))`

| k   | Cặp được so sánh | Điều kiện giá trước >= giá sau | Kết quả       |
| --- | ---------------- | ------------------------------ | ------------- |
| 0   | FT101 và FT103   | 250 >= 250                     | Đúng, báo sai |

Hàm trả về:

`Sai ở vị trí 1: FT101 đứng trước FT103`

Nguyên nhân: dòng `if a[1] >= b[1]` coi hai chuyến cùng giá là sai thứ tự.

Quy tắc bị hiểu sai: cùng giá phải xét tiếp giờ khởi hành, không được tự động coi là sai.

### 1.2. Chạy tay tuyến một chuyến

Dữ liệu:

```python
[("07:00", 310, "FT102")]
```

| k   | Cặp được truy cập      | Kết quả                  |
| --- | ---------------------- | ------------------------ |
| 0   | ranking[0], ranking[1] | ranking[1] không tồn tại |

Chương trình phát sinh `IndexError`.

Nguyên nhân là vòng lặp chạy đến `len(ranking) - 1`, trong khi phần tử cuối không có phần tử đứng sau.

Cách sửa:

`range(len(ranking) - 1)`

Với bảng rỗng hoặc một chuyến, vòng lặp không chạy và hàm trả về `Đúng thứ tự`.

Máy chủ B và C không phát sinh lỗi vì hàm gặp cặp vi phạm và trả về ngay trước khi truy cập đến chỉ số vượt giới hạn.

## 2. Phân tích lỗi điều kiện so sánh

Dòng cũ:

`if a[1] >= b[1]:`

Nếu chỉ đổi thành:

`if a[1] > b[1]:`

Máy chủ A sẽ không còn bị báo sai vì giá bằng nhau.

Tuy nhiên, máy chủ B cũng không bị phát hiện vì hai chuyến đều có giá 250.

Điều kiện còn thiếu là so sánh giờ khởi hành khi giá bằng nhau.

### 2.1. Cách viết bằng tuple

```python
if (a[1], a[0]) > (b[1], b[0]):
    return "Sai ở vị trí %d: %s đứng trước %s" % (
        k + 1, a[2], b[2]
    )
```

Tuple ưu tiên so sánh giá trước. Nếu giá bằng nhau, Python tự động so sánh giờ.

### 2.2. Cách viết bằng if lồng nhau

```python
if a[1] > b[1]:
    return "Sai ở vị trí %d: %s đứng trước %s" % (
        k + 1, a[2], b[2]
    )
elif a[1] == b[1] and a[0] > b[0]:
    return "Sai ở vị trí %d: %s đứng trước %s" % (
        k + 1, a[2], b[2]
    )
```

### 2.3. Chạy tay máy chủ B

Dữ liệu:

```python
sai_gio = [
    ("09:15", 250, "FT103"),
    ("05:30", 250, "FT101"),
    ("10:00", 275, "FT110")
]
```

| k   | Cặp            | So sánh giá | So sánh giờ   | Kết quả |
| --- | -------------- | ----------- | ------------- | ------- |
| 0   | FT103 và FT101 | 250 = 250   | 09:15 > 05:30 | Sai     |

Kết quả:

`Sai ở vị trí 1: FT103 đứng trước FT101`

Hai cách viết tuple và if lồng nhau cho cùng kết quả.

## 3. Ảnh hưởng của từng lỗi

| Loại bảng       | Ảnh hưởng của mã cũ                               |
| --------------- | ------------------------------------------------- |
| Bảng đúng       | Có thể báo sai khi hai chuyến cùng giá            |
| Bảng sai giờ    | Không phát hiện nếu chỉ đổi >= thành >            |
| Bảng sai giá    | Phát hiện nếu giá chuyến trước lớn hơn chuyến sau |
| Bảng rỗng       | Không có lỗi nếu sửa vòng lặp đúng                |
| Bảng một chuyến | Gây IndexError do truy cập phần tử tiếp theo      |

## 4. Số phép so sánh và độ phức tạp

Với n chuyến, số cặp kề nhau tối đa là:

`n - 1`

Do đó, số phép so sánh cặp tối đa là n - 1.

Độ phức tạp thời gian:

- Trường hợp tốt nhất: O(1), nếu bảng rỗng hoặc một chuyến.
- Trường hợp xấu nhất: O(n), nếu phải kiểm tra hết bảng.
- Bộ nhớ phụ: O(1), không tạo danh sách mới.

### So với cách dùng sorted

Nếu dùng `sorted()` để tạo bảng mới rồi so sánh hai danh sách:

- Thời gian sắp xếp: O(n log n).
- Bộ nhớ phụ: O(n).
- Phải thực hiện thêm thao tác sắp xếp dù mục tiêu chỉ là kiểm tra.

Cách duyệt từng cặp kề nhau hiệu quả hơn vì chỉ cần O(n) thời gian và O(1) bộ nhớ phụ.

## 5. Bốn bộ dữ liệu kiểm thử

### Trường hợp 1: Bảng rỗng

Input:

```python
check_ranking([])
```

Kết quả mong đợi:

`Đúng thứ tự`

### Trường hợp 2: Hai chuyến trùng giá và giờ

Input:

```python
check_ranking([
    ("08:00", 250, "FT201"),
    ("08:00", 250, "FT202")
])
```

Kết quả mong đợi:

`Đúng thứ tự`

Hai chuyến được phép đứng theo thứ tự bất kỳ.

### Trường hợp 3: Cặp sai ở cuối bảng

Input:

```python
check_ranking([
    ("05:00", 200, "FT301"),
    ("06:00", 250, "FT302"),
    ("07:00", 300, "FT303"),
    ("08:00", 275, "FT304")
])
```

Kết quả mong đợi:

`Sai ở vị trí 3: FT303 đứng trước FT304`

### Trường hợp 4: Cặp sai ở đầu bảng

Input:

```python
check_ranking([
    ("09:15", 250, "FT103"),
    ("05:30", 250, "FT101"),
    ("10:00", 275, "FT110")
])
```

Kết quả mong đợi:

`Sai ở vị trí 1: FT103 đứng trước FT101`

## 6. Kết quả kiểm thử

| Trường hợp                  | Kết quả mong đợi |
| --------------------------- | ---------------- |
| Bảng rỗng                   | Đúng thứ tự      |
| Hai chuyến trùng giá và giờ | Đúng thứ tự      |
| Cặp sai ở cuối              | Sai ở vị trí 3   |
| Cặp sai ở đầu               | Sai ở vị trí 1   |

## 7. Kết luận

Hàm kiểm tra được sửa bằng cách duyệt từng cặp kề nhau và so sánh tuple `(giá, giờ)`.

Vòng lặp chỉ chạy đến `len(ranking) - 1`, tránh lỗi truy cập vượt chỉ số.

Hàm không sắp xếp lại dữ liệu, không thay đổi danh sách đầu vào và trả về cặp vi phạm đầu tiên theo đúng đặc tả.
