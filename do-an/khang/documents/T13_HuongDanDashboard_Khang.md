# T13 Dashboard kết quả kiểm tra BranchFlow

Bá Thành Chí Khang, Nhóm 7. Cập nhật 05/12/2026.

Phạm vi là đồ án SQA/QC trên BranchFlow đã có MVP và đã triển khai. Kết quả dưới đây là kiểm tra kỹ thuật bằng HTTP/API và form Web trả HTML từ máy chủ trên đợt Azure ngày 22/11. Số liệu T07 local được trình bày ở mục 3.

## 1 Kết quả tổng hợp

Dashboard dashboard.html là tệp độc lập, mở cục bộ, không gửi dữ liệu ra ngoài và không cần dịch vụ hosting. Nội dung nhúng từ dashboard-data.json của bản cập nhật. Có tìm kiếm, lọc nhóm, vai trò, kết quả và tải CSV theo bộ lọc.

| Chỉ số | Giá trị và cách hiểu |
| --- | --- |
| Kiểm tra chính HTTP API | 96 bản ghi KH-001 đến KH-096 |
| Lần đầu của bộ chính | 95 đạt, 1 gián đoạn phản hồi |
| Kết quả cuối của bộ chính | 96 đạt sau khi KH-085 được xác minh lại bằng RT-002 |
| Web qua HTTP | 12 kiểm tra bổ sung, đều đạt |
| Tổng mẫu kỹ thuật | 108 kiểm tra riêng biệt; 108 đạt theo kết quả cuối |
| Lỗi nghiệp vụ xác nhận | 0 trong phạm vi mẫu; không phải kết luận không có lỗi toàn hệ thống |
| Thời điểm chốt | 2026-11-22T10:56:04.902216+00:00 |
| Bản triển khai Azure | Chưa xác nhận mã bản phát hành |

## 2 Phân bố theo nhóm

| Nhóm | Số kiểm tra |
| --- | --- |
| Web | 2 |
| Auth | 23 |
| Scope | 18 |
| Input | 21 |
| Menu | 1 |
| Orders | 14 |
| Inventory | 3 |
| Revenue | 5 |
| Reports | 8 |
| Concurrency | 1 |
| Web HTTP | 12 |

## 3 Đọc kết quả theo đợt

Mở dashboard.html hoặc tải bản HTML từ Drive rồi mở bằng trình duyệt. Chọn đợt T07 local, 29/11/2026 để xem 47 ca của T05: 39 Pass, 0 Fail, 4 Blocked và 4 Not Run. Mẫu số 47 gồm toàn bộ ca trong đợt. Tỷ lệ đạt trong số đã thực thi là 39 trên 39, còn tỷ lệ thực thi là 39 trên 47.

Chọn Azure demo, 22/11/2026 để xem 108 phép kiểm kỹ thuật lịch sử. Bộ chính đạt 95 trên 96 lần đầu. Sau khi RT-002 kiểm tra lại KH-085 và nhận 409, bộ chính đạt 96 trên 96. Thêm 12 phép kiểm HTTP của Web, kết quả cuối là 108 trên 108. Hai đợt có mẫu số riêng.

Bộ .NET tự động T07 đạt 126 trên 128, được ghi tại TRX. Hai bài thất bại được theo dõi bằng một hồ sơ lỗi dữ liệu thử BUG-T07-01. Ca tích hợp kho TC-STK-01 chỉ tính một lần trong mẫu 47 ca. T01 có bộ kiểm thử riêng.

## 4 Tra cứu, xuất CSV và đối chiếu

Có thể kết hợp tìm kiếm theo mã hoặc nội dung với bộ lọc nhóm, vai trò và kết quả. Đợt T07 không có cột vai trò trong bảng nguồn nên bộ lọc vai trò chỉ dùng cho Azure demo. Nút tải CSV xuất các dòng đang hiển thị, dùng UTF-8 có BOM để giữ tiếng Việt.

Tệp T07_DuLieuDashboard_47Ca.csv là bản trích phục vụ dashboard. Liên kết nguồn mở trực tiếp đến CSV T07, kết quả Azure gốc, retest và sổ T08 trên Drive. Dashboard giữ trạng thái Blocked và Not Run như nhật ký T07. Các mục chưa có kết quả vẫn cần nhóm xác nhận trước khi nghiệm thu.

Nguồn đối chiếu [Dashboard HTML](https://drive.google.com/file/d/1KUIAY33NQTpMori8lkU9hFBVqdrOXRPF/view) · [CSV T07](https://drive.google.com/file/d/12NJmYNnNY3EowAjoFYSuZjt1diovOSc1/view) · [TRX T07](https://drive.google.com/file/d/1hpcpWjbMTb_oOzAFKzsBvYnzy8EoB4Rc/view) · [CSV Azure](https://drive.google.com/file/d/1EWKM7M68Hl-BfIs2LFEOsqeJTm_HBMb9/view) · [Sổ lỗi T08](https://drive.google.com/file/d/1OuqKttrDeTBmaIcqkhftTlQfGJ_BeNcS/view)
