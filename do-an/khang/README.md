# Bộ bàn giao SQA QC của Khang

Ngày 22/11/2026. Nhánh ba-thanh-chi-khang.

## 1 Kết quả đã thực hiện

Đã tạo bộ sản phẩm cho T06, T08, T11, T13, T18 và hồ sơ chuẩn bị BT07. Đã chạy kiểm tra kỹ thuật trên demo Azure, có 108 kết quả cuối cùng đạt trong phạm vi HTTP/API và form Web. Chưa có lỗi nghiệp vụ xác nhận trong mẫu; giữ nguyên nhật ký sự cố truy cập và kết quả kiểm tra lại.

| Task | Sản phẩm | Phần còn chờ |
| --- | --- | --- |
| T06 | Môi trường, tài khoản, dữ liệu, runner, hướng dẫn khôi phục | T01, SHA deploy và restore drill |
| T08 | Sổ lỗi/sự cố, quy trình và liên kết retest | Nhật ký T07, lỗi mới và review |
| T11 | 7 đề xuất có căn cứ, ưu tiên và điều kiện kiểm chứng | T09 và nhóm chốt nguồn lực |
| T13 | Dashboard tương tác cục bộ, JSON và CSV nguồn | Nhập T07 chính thức và review |
| T18 | Chương 5 có kế hoạch triển khai, chỉ số và giới hạn | T09, quyết định ưu tiên và đồng bộ báo cáo |
| BT07 | Mẫu biên bản và sổ 9 quan sát của Thành | Phiên thật, biên bản và xác nhận nhóm |

## 2 Dữ liệu đã thay đổi

Chỉ tạo đơn giả lập BF-DEMO-01-20261122-0001 ID 369; báo sai, sửa từ một lên hai ly và hủy chính đơn này có lý do SQA-KH-20261122. Đơn giữ trạng thái CANCELLED và lịch sử; doanh thu trở về mức trước thử. Không sửa catalog, tồn kho, tài khoản, phân công hoặc cấu hình DB.

## 3 Cách đọc số liệu

Bộ chính: 96 phép kiểm, lần đầu 95 PASS và một lỗi nhận phản hồi không xác định; retest RT-002 xác minh đúng 409. Bổ sung 12 phép kiểm Web qua HTTP. Không cộng các lượt chuẩn bị đăng nhập, bước tạo phiên retest hoặc kết quả lịch sử vào 108. Đây không phải 108 test case chức năng đã được duyệt hoặc kết luận toàn hệ thống không có lỗi.



## 4 Những phần chưa hoàn tất

| Mã | Việc còn chờ | Điều kiện |
| --- | --- | --- |
| P01 | Nhóm trưởng xác nhận phạm vi T01 và phiên bản deploy hiện tại | Chờ xác nhận |
| P02 | Diễn tập backup và restore trên bản sao riêng | Chưa thực hiện |
| P03 | Kiểm thử UI tương tác và responsive trên trình duyệt | Chưa thực hiện |
| P04 | Nhận test case T05 và nhật ký T07 chính thức | Chờ đầu vào |
| P05 | Retest lỗi mới hoặc bản sửa nếu có | Chưa phát sinh trong lượt này |
| P06 | Đối chiếu đánh giá T09 và chốt ưu tiên nguồn lực | Chờ đầu vào |
| P07 | Nhập xuất kho hợp lệ và chặn xuất vượt tồn trên fixture riêng | Chưa thực hiện |
| P08 | Xác nhận lịch nền tảng phiên bản và họp Walkthrough thật | Chưa thực hiện |
| P09 | Chốt quyết định người xử lý và hạn cho QS01 đến QS09 | Chờ phiên |
| P10 | Gửi báo cáo và chuyển trạng thái trên trang quản lý | Chưa gửi trên trang |

## 5 Trạng thái bàn giao

Nhánh được sử dụng là ba-thanh-chi-khang; không tạo nhánh mới hoặc sửa sản phẩm của thành viên khác. Bản DOCX, dữ liệu và dashboard được đóng gói cùng mã nguồn tài liệu để review. Liên kết GitHub và Drive thực tế được ghi trong delivery-links.json khi thao tác lưu hoàn tất.

Trang quản lý hiện yêu cầu đăng nhập để gửi báo cáo hoặc cập nhật trạng thái. Không tự đánh dấu Hoàn thành khi còn đầu vào phụ thuộc hoặc chưa có review. Mẫu báo cáo từng task trong report-drafts.json nêu rõ sản phẩm, bằng chứng và phần còn chờ để Khang gửi sau khi đăng nhập.


## Mở sản phẩm

Mở dashboard.html trực tiếp bằng trình duyệt. Tài liệu DOCX và bản Markdown ở documents. Hồ sơ BT07 ở bai-tap/walkthrough/khang. Dữ liệu nguồn ở evidence/2026-11-22; không chứa mật khẩu hoặc token.

## Lặp lại kiểm tra

Runner check_public.py cần biến môi trường BRANCHFLOW_DEMO_PASSWORD. Runner tạo một đơn giả lập và hủy đúng đơn đó; đọc hướng dẫn T06 và xác nhận môi trường trước khi chạy. Không chạy seed/reset public. Bộ nguyên bản và retest được giữ riêng.
