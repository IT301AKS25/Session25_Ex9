# Phân tích và thiết kế: bảng test cho hàm lọc hàng sắp hết

## 1. Input / Output

| Hàm              | Đầu vào                                | Kết quả khi hợp lệ              | Xử lý bẫy                                                  |
| ---------------- | -------------------------------------- | ------------------------------- | ---------------------------------------------------------- |
| `groups_of`      | Một dòng test                          | List nhóm biên                  | Một dòng có thể thuộc nhiều nhóm hoặc không thuộc nhóm nào |
| `missing_groups` | List các dòng test                     | List nhóm còn thiếu             | Bảng rỗng trả về đủ 5 nhóm                                 |
| `first_kill`     | Bảng test, hàm cần thử                 | Số thứ tự dòng bị lỗi hoặc None | Bắt ngoại lệ, truyền bản sao stock để tránh sửa bảng       |
| `table_report`   | Bảng test, hàm đúng, danh sách hàm lỗi | List thông báo đánh giá         | Báo sai dòng nếu bản đúng không khớp expected              |

## 2. Bốn bản lỗi

| Bản lỗi | Dòng lệnh sai              | Nhóm biên                | Dữ liệu nhỏ nhất làm lộ lỗi      | Kết quả sai / đúng          |
| ------- | -------------------------- | ------------------------ | -------------------------------- | --------------------------- |
| 1       | `quantity <= threshold`    | Một phần tử, đúng ngưỡng | `[("A", 5)]`, ngưỡng 5           | `["A"]` / `[]`              |
| 2       | Không dùng `sorted()`      | Đảo ngược                | `[("B", 1), ("A", 1)]`, ngưỡng 5 | `["B", "A"]` / `["A", "B"]` |
| 3       | `min()` trên stock rỗng    | Rỗng                     | `[]`, ngưỡng 5                   | ValueError / `[]`           |
| 4       | `0 < quantity < threshold` | Hàng tồn 0               | `[("A", 0)]`, ngưỡng 5           | `[]` / `["A"]`              |

## 3. Thiết kế bảng CASES

| Dòng | stock, threshold                      | Kết quả mong đợi | Nhóm biên                          | Bắt bản lỗi |
| ---- | ------------------------------------- | ---------------- | ---------------------------------- | ----------- |
| 1    | `([], 5)`                             | `[]`             | Rỗng                               | 3           |
| 2    | `([("A", 9)], 5)`                     | `[]`             | Một phần tử, không tồn tại         | Không       |
| 3    | `([("A", 5)], 5)`                     | `[]`             | Một phần tử                        | 1           |
| 4    | `([("B", 0), ("A", 1)], 5)`           | `["A", "B"]`     | Đảo ngược                          | 2, 4        |
| 5    | `([("C", 6), ("B", 6), ("A", 6)], 5)` | `[]`             | Có trùng, đảo ngược, không tồn tại | Không       |

Bảng có 5 dòng, phủ đủ 5 nhóm biên và bắt được cả 4 bản lỗi.

## 4. Giải thuật first_kill và lưu đồ

### Giải thuật

- B1: Nhận bảng test và hàm cần kiểm tra.
- B2: Duyệt từng dòng, đánh số từ 1.
- B3: Tạo bản sao của stock.
- B4: Gọi hàm với stock bản sao và threshold.
- B5: So sánh kết quả với expected.
- B6: Nếu kết quả khác hoặc có ngoại lệ, trả về số thứ tự dòng.
- B7: Nếu tất cả dòng đều đạt, trả về None.

### Lưu đồ

```text
       BẮT ĐẦU
           |
     Nhận cases, func
           |
      Duyệt từng dòng
           |
     Sao chép stock
           |
      Gọi hàm func
           |
     +-----+------+
     |            |
  Báo lỗi?     Có kết quả
     |            |
     |       So sánh expected
     |            |
     +-----+------+
           |
     Có khác nhau?
       /       \
     Có         Không
      |           |
 Trả số dòng   Dòng tiếp theo
      |           |
      |      Còn dòng không?
      |        /       \
      |      Có        Không
      |       |          |
      |    Lặp lại    Trả None
      |       |
      +-------+
          |
        KẾT THÚC
```
