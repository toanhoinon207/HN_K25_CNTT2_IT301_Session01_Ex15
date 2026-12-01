
# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | ["KH01", "KH01"], 2 | ["KH01"] | [] | Sai | ["KH01"] / ["KH01"] |
| 2 | ["KH01", "kh01 ", " KH01"], 2 | ["KH01"] | [] | Sai | ["KH01"] / ["KH01"] |
| 3 | ["KH09", "KH02", "KH09", "KH02"], 1 | ["KH02", "KH09"] | ["KH09", "KH02"] | Sai | ["KH02", "KH09"] / ["KH02", "KH09"] |
| 4 | ["KH01", "KH02"], 2 | [] | [] | Đúng | [] / [] |
| 5 | [], 2 | [] | [] | Đúng | [] / [] |
| 6 | ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2 | ["KH01", "KH03"] | [] | Sai | ["KH01", "KH03"] / ["KH01", "KH03"] |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1. Sai điều kiện ngưỡng | Bộ 1 | buyers.count(b) > min_orders | Dùng > thay vì >= nên bỏ qua khách có đúng số đơn yêu cầu |
| 2. Không chuẩn hóa mã khách | Bộ 2 | buyers.count(b) | Phân biệt chữ hoa, chữ thường và khoảng trắng |
| 3. Sai thứ tự kết quả | Bộ 3 | return result | Trả về theo thứ tự xuất hiện thay vì tăng dần theo mã |

### Chạy tay lỗi 1

buyers = ["KH01", "KH01"]
min_orders = 2

| Lượt | b | count(b) | Điều kiện > 2 | result |
|---|---|---|---|---|
| 1 | KH01 | 2 | False | [] |
| 2 | KH01 | 2 | False | [] |

Kết quả AI: []
Kết quả đúng: ["KH01"]

Cách sửa: thay > bằng >=.

### Chạy tay lỗi 2

buyers = ["KH01", "kh01 ", " KH01"]
min_orders = 2

| Lượt | b | count(b) | Điều kiện > 2 | result |
|---|---|---|---|---|
| 1 | "KH01" | 1 | False | [] |
| 2 | "kh01 " | 1 | False | [] |
| 3 | " KH01" | 1 | False | [] |

Ba mã trên thực chất thuộc cùng một khách hàng.

Kết quả AI: []
Kết quả đúng: ["KH01"]

Cách sửa: chuẩn hóa mã bằng strip().upper() trước khi đếm.

### Chạy tay lỗi 3

buyers = ["KH09", "KH02", "KH09", "KH02"]
min_orders = 1

| Lượt | b | count(b) | b not in result | result |
|---|---|---|---|---|
| 1 | KH09 | 2 | True | ["KH09"] |
| 2 | KH02 | 2 | True | ["KH09", "KH02"] |
| 3 | KH09 | 2 | False | ["KH09", "KH02"] |
| 4 | KH02 | 2 | False | ["KH09", "KH02"] |

Kết quả AI: ["KH09", "KH02"]
Kết quả đúng: ["KH02", "KH09"]

Cách sửa: sắp xếp result tăng dần trước khi trả về.

## 3. Độ phức tạp thật của mã AI

- Số lần so sánh của count() với n đơn của n khách khác nhau: n^2
- Số lần so sánh của in result: 0
- Big-O thời gian: O(n²); bộ nhớ phụ: O(n)
- Thời gian đo với 50.000 đơn: 36.1103 giây (Python 3.12.10, máy Intel64 Family 6 Model 186 Stepping 3, GenuineIntel)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp for b in buyers | Sửa | Duyệt danh sách mã khách đã chuẩn hóa |
| buyers.count(b) > min_orders | Sửa | Đếm trên danh sách đã chuẩn hóa và thay > bằng >= |
| b not in result và append | Giữ | Tránh thêm trùng mã khách vào kết quả |
| Giá trị trả về result | Sửa | Sắp xếp tăng dần trước khi trả về |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Không phản ánh đúng chi phí của count() và list kết quả |

## 5. Giải pháp thứ hai

Ý tưởng:

- Tạo list mới chứa các mã khách đã chuẩn hóa.
- Sắp xếp list tăng dần theo mã khách.
- Các mã giống nhau sẽ nằm cạnh nhau.
- Duyệt và đếm số lần xuất hiện liên tiếp của mỗi mã.
- Nếu số đơn >= min_orders thì thêm mã vào result.
- Không thay đổi list đầu vào.
- Không sử dụng set, dict hoặc collections.

Mã giả:

```
FUNCTION loyal_customers_fast(buyers, min_orders):
    normalized = list rỗng
    result = list rỗng

    FOR b IN buyers:
        thêm b.strip().upper() vào normalized

    sắp xếp normalized tăng dần

    i = 0

    WHILE i < độ dài normalized:
        j = i + 1

        WHILE j < độ dài normalized
              AND normalized[j] == normalized[i]:
            j = j + 1

        count = j - i

        IF count >= min_orders:
            thêm normalized[i] vào result

        i = j

    RETURN result
END FUNCTION
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n²) | O(n log n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | Chưa hoàn thành sau thời gian giới hạn đo | 0,014 giây |
| Dễ đọc | Đơn giản, dễ hiểu | Phức tạp hơn do sử dụng hai chỉ số |
| Phù hợp với 100 đơn / 50.000 đơn | Phù hợp với 100 đơn, không phù hợp với 50.000 đơn | Phù hợp với cả 100 đơn và 50.000 đơn |

Giải pháp chọn cho báo cáo quý và lý do:

- Chọn loyal_customers_fast vì có độ phức tạp
O(n log n), nhanh hơn O(n²) của mã AI đã sửa.
- Giải pháp xử lý đúng ngưỡng số đơn, chuẩn hóa mã,
sắp xếp kết quả và không thay đổi list đầu vào.
- Phù hợp với gian hàng có 50.000 đơn mỗi quý.