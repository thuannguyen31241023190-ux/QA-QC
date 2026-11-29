# Báo cáo bàn giao công việc của Khang

Bá Thành Chí Khang • Nhóm 7 • Ngày 22/11/2026

## 1 Kết quả đã thực hiện

Đã tạo bộ sản phẩm cho T06, T08, T11, T13, T18 và hồ sơ chuẩn bị BT07. Đã chạy kiểm tra kỹ thuật trên demo Azure, có 108 kết quả cuối cùng đạt trong phạm vi HTTP/API và form Web. Chưa có lỗi nghiệp vụ xác nhận trong mẫu; giữ nguyên nhật ký sự cố truy cập và kết quả kiểm tra lại.

| Task | Sản phẩm | Phần còn chờ |
| --- | --- | --- |
| T06 | Môi trường, tài khoản, dữ liệu, runner, hướng dẫn khôi phục | SHA deploy, fixture dùng chung và restore drill |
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
| P01 | Xác nhận phiên bản deploy hiện tại và đối chiếu điều kiện T01 | Chờ xác nhận |
| P02 | Diễn tập backup và restore trên bản sao riêng | Chưa thực hiện |
| P03 | Kiểm thử UI tương tác và responsive trên trình duyệt | Chưa thực hiện |
| P04 | Nhận test case T05 và nhật ký T07 chính thức | Chờ đầu vào |
| P05 | Retest lỗi mới hoặc bản sửa nếu có | Chưa phát sinh trong lượt này |
| P06 | Đối chiếu đánh giá T09 và chốt ưu tiên nguồn lực | Chờ đầu vào |
| P07 | Nhập xuất kho hợp lệ và chặn xuất vượt tồn trên fixture riêng | Chưa thực hiện |
| P08 | Xác nhận lịch nền tảng phiên bản và họp Walkthrough thật | Chưa thực hiện |
| P09 | Chốt quyết định người xử lý và hạn cho QS01 đến QS09 | Chờ phiên |
| P10 | Gửi báo cáo và chuyển trạng thái trên trang quản lý | Đã bàn giao trên Jira 29/11 |

## 5 Trạng thái bàn giao

Nhánh được sử dụng là ba-thanh-chi-khang; không tạo nhánh mới hoặc sửa sản phẩm của thành viên khác. Bản DOCX, dữ liệu và dashboard được đóng gói cùng mã nguồn tài liệu để review. Liên kết GitHub và Drive thực tế được ghi trong delivery-links.json khi thao tác lưu hoàn tất.

Đã đọc được Jira qua phiên trình duyệt đăng nhập ngày 29/11; trạng thái bàn giao thực tế xem delivery-links.json. Không tự đánh dấu Hoàn thành khi còn đầu vào phụ thuộc hoặc chưa có review. Mẫu báo cáo từng task trong report-drafts.json nêu rõ sản phẩm, bằng chứng và phần còn chờ để đối chiếu khi cập nhật Jira.


## Cập nhật bàn giao 29/11/2026 · BÀN GIAO

Đối chiếu ngày 29/11/2026: T01 (KAN-1) hiện Done; tài liệu T01 cập nhật 28/11 xác định P01–P08. Đây là đối chiếu tài liệu và Jira, không phải chạy lại kiểm thử ngày 22/11. 127 Passed trong T01 là bộ local .NET 10.0.403 / BranchFlow_Test của Thuận; không cộng vào 108 kiểm tra HTTP/API và Web của Khang, không suy ra kết quả giao diện hoặc bản Azure hiện tại.

Năm sản phẩm Khang được đối chiếu với KAN-5, KAN-7, KAN-9, KAN-12 và KAN-15; lưu vào thư mục Drive tương ứng trong mô tả Jira. Bản gói chung vẫn dùng để tải toàn bộ minh chứng. Đường dẫn và trạng thái thực tế được ghi tại delivery-links.json.

Phần còn thiếu: xác nhận deployment/DB/fixture và khôi phục; kết quả T07, đánh giá T09, review nhóm, retest bản sửa nếu phát sinh và phiên Walkthrough thật. T01 không còn là việc chờ hoàn tất. Không báo cáo các phụ thuộc này đã xong.

GitHub: lần thử đẩy nhánh ba-thanh-chi-khang ngày 29/11 vẫn thiếu xác thực Git (Cannot prompt / could not read Username). Các commit cục bộ và gói tải trên Drive được giữ đầy đủ; không ghi đã push khi remote chưa đổi.
