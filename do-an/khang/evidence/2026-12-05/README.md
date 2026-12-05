# Kiểm tra bản cập nhật T08 và T13 ngày 05/12/2026

Nhật ký nguồn T07 ngày 29/11 có 47 mã ca duy nhất. Đối chiếu từng dòng xác nhận 39 Pass, 0 Fail, 4 Blocked và 4 Not Run. Bảng trích phục vụ dashboard nằm trong cùng thư mục. [CSV T07 gốc](https://drive.google.com/file/d/12NJmYNnNY3EowAjoFYSuZjt1diovOSc1/view)

Đã đối chiếu 108 mã Azure với dữ liệu gốc và RT-002. Bộ chính đạt 95/96 lần đầu, sau retest đạt 96/96. Cộng 12 phép kiểm Web HTTP trong cùng đợt Azure cho kết quả 108/108. Đợt local T07 và bộ TRX tự động được hiển thị theo nguồn riêng.

Đã mở dashboard trên Chrome và kiểm tra tổng số, tìm theo mã, lọc nhóm, vai trò, kết quả, lọc kết hợp, trạng thái không có kết quả và liên kết RT-002. Tệp CSV tải xuống chỉ chứa dòng đang lọc, có BOM UTF-8, giữ tiếng Việt và dùng xuống dòng CRLF. Ở 360 px, khung bảng cuộn ngang trong khi trang nằm gọn trong viewport. [Ảnh lọc trên Chrome](https://drive.google.com/file/d/1gXjxSx8ZZ9Pwd5vM-3nr1WNKsJRyrOr7/view) · [Ảnh giao diện 360 px](https://drive.google.com/file/d/167ykQKlR4g7xdkMERqMjwob8q1HDRqcU/view) · [CSV xuất thử](https://drive.google.com/file/d/1iI2Y_xzzetOcXhknBBEsT3_DlN4kEyAo/view)

Khang theo dõi KH-ENV-01 và BUG-T07-01 trong sổ T08. KH-ENV-01 còn mở để xác minh nguyên nhân. BUG-T07-01 chờ người xử lý, bản sửa và kết quả kiểm thử lại. Các bài kiểm tra trình duyệt ở đây áp dụng cho dashboard.
