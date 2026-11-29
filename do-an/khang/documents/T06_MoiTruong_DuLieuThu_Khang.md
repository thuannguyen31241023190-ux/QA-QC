# T06 Môi trường và dữ liệu kiểm thử BranchFlow

Người phụ trách Bá Thành Chí Khang • Nhóm 7 • Ngày tổng hợp 22/11/2026

Phạm vi là đồ án SQA/QC trên BranchFlow đã có MVP và đã triển khai. Kết quả dưới đây là kiểm tra kỹ thuật bằng HTTP/API và form Web trả HTML từ máy chủ, không phải nghiệm thu người dùng hoặc kiểm thử giao diện tương tác.

## 1 Kết quả chuẩn bị

Đã xác minh truy cập Web và API, đăng nhập bốn vai trò, lập dữ liệu thử có thể tái sử dụng và hoàn tất vòng đời một đơn giả lập. Hồ sơ đủ để Thành tiếp tục thiết kế và thực thi ca trong phạm vi nhóm thống nhất. T01 đã Done theo Jira ngày 29/11; T06 còn cần xác nhận SHA deploy, fixture dùng chung và điều kiện khôi phục trước khi đóng task.

| Thành phần | Thông tin xác minh hoặc nguồn |
| --- | --- |
| Web | https://branchflow-team-web-khang153.azurewebsites.net/login |
| API | https://branchflow-team-api-khang153.azurewebsites.net |
| Cách xác minh | HTTPS có kiểm tra chứng chỉ mặc định; HTTP API và form Web có CSRF |
| Máy chạy kiểm tra | Windows-11-10.0.26300-SP0; Python 3.12.14 urllib |
| Mã nguồn đối chiếu | a7f0115b3fd8ac862bf6bceaa0c6ee6f420d6e76 |
| Phiên bản deploy | Chưa có xác nhận SHA hiện tại từ chủ triển khai |
| Tài liệu deploy trước | Hồ sơ 19/11 ghi candidate 05c6b165132809958c69929b95efac900925043b; không mặc định vẫn là binary hiện tại |
| Cơ sở dữ liệu | Tài liệu nguồn ghi Azure SQL BranchFlow_GroupDemo; chưa trực tiếp xác minh cấu hình hoặc sao lưu |
| Tài nguyên đọc được | Employee thấy 70 món, 14 topping và 4 nhóm ghi chú tại BF-DEMO-01 |



## 2 Tài khoản và phạm vi dữ liệu

| Vai trò | Tên tài khoản thử | Phạm vi quan sát |
| --- | --- | --- |
| Employee | demo.employee.a | BF-DEMO-01; từ chối kho và menu BF-DEMO-02 |
| Admin Chi nhánh | demo.branchadmin.01 | BF-DEMO-01; không tạo phân công |
| Admin Tổng | demo.systemadmin | BF-DEMO-01, 02 và 03 |
| Owner | demo.owner | Ba chi nhánh; không dùng API quản trị tài khoản hoặc tạo chi nhánh |

Mật khẩu do thành viên cung cấp qua kênh riêng, không đưa vào tài liệu, kho mã hoặc minh chứng. Không tạo mới tài khoản, đổi phân quyền hay mật khẩu trong lượt chuẩn bị này.

## 3 Bộ dữ liệu đã quan sát và đã dùng

| Dữ liệu | Giá trị |
| --- | --- |
| Chi nhánh trong quyền | BF-DEMO-01, ID 1 |
| Chi nhánh ngoài quyền | BF-DEMO-02, ID 2 |
| Món và size | ĐÁ ME ĐẬU PHỘNG; ProductSizeId 27; 500ML; 22.000 đồng |
| Topping | Demo - Pudding, ID 3, giá 8.000 đồng, tối đa 3 phần mỗi ly |
| Đơn giả lập | BF-DEMO-01-20261122-0001, ID 369 |
| Vòng đời đã xác minh | 1 ly 30.000 đồng; sửa 2 ly 60.000 đồng; hủy có lý do; doanh thu về mức trước lượt thử |
| Tồn kho | So sánh 12 dòng tồn trước và sau bán; không tự động trừ nguyên liệu |

test-data.json chứa payload hợp lệ và ID thực tế; results.json chứa các payload sai dữ liệu để kiểm tra biên. Trước lượt mới phải đọc lại menu, không mặc định ID hoặc giá còn giữ nguyên.



## 4 Hướng dẫn thiết lập và lặp lại

Bước 1. Nhận phạm vi được duyệt, URL và SHA deploy từ người vận hành. Ghi ngày giờ, người thực hiện và phương pháp kiểm tra. Chỉ sử dụng tài khoản demo trong đúng môi trường đã thống nhất.

Bước 2. Mở Web HTTPS, kiểm tra API không xác thực trả 401, đăng nhập theo từng vai trò và đọc phạm vi chi nhánh. Với kiểm thử UI, dùng trình duyệt thật và ghi phiên bản; lượt này chưa có bằng chứng UI.

Bước 3. Đọc menu, chọn món và topping còn bán. Đặt tiền tố SQA-KH-ngày chạy trong lý do báo sai, sửa và hủy của chính đơn được tạo. Ghi mã đơn ngay khi nhận 201 để tránh gửi lại đơn khi kết quả chưa rõ.

Bước 4. Chạy scripts/check_public.py với biến môi trường BRANCHFLOW_DEMO_PASSWORD đã cấp an toàn cho tiến trình. Không ghi giá trị vào file. Runner có thể tạo một đơn mới; đọc cảnh báo và xác nhận môi trường thử trước mỗi lượt. scripts/retest_and_web.py dành cho lượt đơn đã ghi trong results.json, không dùng làm runner tổng quát.

Bước 5. Lưu JSON/CSV, đọc lại đơn và lịch sử; hủy đúng đơn giả lập đã tạo bằng lý do kiểm thử, đối chiếu doanh thu. Không xóa đơn hoặc reset dữ liệu dùng chung. Đăng xuất mọi phiên của runner.

## 5 Khôi phục và điều kiện bàn giao

Dữ liệu catalog và tồn kho được giữ nguyên. Đơn 369 giữ trạng thái CANCELLED và audit trail; không xóa bản ghi. Nếu phát hiện thao tác ngoài phạm vi, dừng runner, lưu mã đối tượng và nhờ chủ môi trường đối chiếu. Không tự khôi phục toàn DB dùng chung.

Đối với restore drill, người quản trị DB xác minh backup hoặc Azure SQL PITR, phục hồi vào DB riêng, chạy kiểm tra tính toàn vẹn và smoke test trên bản sao. Chỉ ghi đạt khi có log thời điểm, nguồn backup, DB đích, kết quả đối chiếu và người xác nhận. Chưa thực hiện hoạt động này trong lượt hiện tại.

Nguồn: https://github.com/TN13007/BranchFlow/tree/a7f0115b3fd8ac862bf6bceaa0c6ee6f420d6e76/docs/mvp-scope.md ; docs/sprint5/Database-Demo-Operations.md tại cùng SHA; evidence/2026-11-22/results.json và retest-and-web.json. Không đưa bảng lương, điều chuyển, kiểm kê/duyệt hoặc kiểm tải mở rộng vào kết quả MVP.


## Cập nhật bàn giao 29/11/2026 · KAN-5

Đối chiếu ngày 29/11/2026: T01 (KAN-1) hiện Done; tài liệu T01 cập nhật 28/11 xác định P01–P08. Đây là đối chiếu tài liệu và Jira, không phải chạy lại kiểm thử ngày 22/11. 127 Passed trong T01 là bộ local .NET 10.0.403 / BranchFlow_Test của Thuận; không cộng vào 108 kiểm tra HTTP/API và Web của Khang, không suy ra kết quả giao diện hoặc bản Azure hiện tại.

P01–P02: đã có tài khoản demo bốn vai trò và dữ liệu quyền chi nhánh trong minh chứng 22/11. P03–P05: có catalog và đơn 369 đã hủy, payload, audit và đối chiếu giá. P06–P07: có ảnh chụp dữ liệu tồn qua API và đối chiếu doanh thu; chưa kiểm chứng đầy đủ thao tác nhập/xuất kho trên demo. P08: chỉ kiểm tra ranh giới truy cập, chưa kiểm thử toàn bộ quản trị nhân sự.

T01 yêu cầu tối thiểu hai chi nhánh, món đang bán/tạm ngưng, đơn hợp lệ/đã hủy và số tồn cho nhập/xuất. Không coi danh sách ba chi nhánh có quyền xem là đã kiểm thử nghiệp vụ cả ba. Cần Thành đọc lại catalog và tồn trước T07; không dùng lại ID/giá ngày 22/11 khi chưa đọc lại.

Còn cần chủ triển khai xác nhận SHA binary Azure, cấu hình DB dùng chung và phương án khôi phục; dữ liệu món tạm ngưng và fixture nhập/xuất cần xác nhận. Hồ sơ môi trường đã có để review, nhưng chưa thể tuyên bố hoàn thành toàn bộ điều kiện T06. Không cần chờ xác định lại phạm vi T01.
