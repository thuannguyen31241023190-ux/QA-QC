# T08 Báo cáo lỗi và theo dõi kiểm tra lại

Người phụ trách Bá Thành Chí Khang • Nhóm 7 • Ngày tổng hợp 22/11/2026

Phạm vi là đồ án SQA/QC trên BranchFlow đã có MVP và đã triển khai. Kết quả dưới đây là kiểm tra kỹ thuật bằng HTTP/API và form Web trả HTML từ máy chủ, không phải nghiệm thu người dùng hoặc kiểm thử giao diện tương tác.

## 1 Kết luận trong phạm vi kiểm tra

Chưa xác nhận lỗi nghiệp vụ từ lượt HTTP/API này. Bộ chính có 96 kiểm tra: 95 đạt ở lần đầu, 1 không nhận phản hồi HTTP tại KH-085; kiểm tra lại RT-002 trả 409 đúng kỳ vọng. Có thêm 12 kiểm tra form Web, cookie và đăng xuất bằng HTTP, đều đạt. Không chuyển quan sát đọc mã thành lỗi đã tái hiện.

## 2 Phân loại bản ghi

| Loại | Số và trạng thái | Căn cứ |
| --- | --- | --- |
| Lỗi sản phẩm xác nhận | 0 trong phạm vi lượt thử | Không có kết quả sai kỳ vọng còn tồn tại sau retest |
| Sự cố truy cập | 1 hồ sơ KH-ENV-01 | Timeout đăng nhập ban đầu và gián đoạn phản hồi KH-085; nguyên nhân chưa rõ |
| Giới hạn đăng nhập | 429 theo cửa sổ giới hạn | Lượt chuẩn bị lặp nhiều lần; không gọi là lỗi sản phẩm |
| Quan sát Walkthrough | 9 quan sát QS-01 đến QS-09 của Thành | Chờ phiên và xác minh; không đưa vào biểu đồ lỗi đã xác nhận |

## 3 KH ENV 01 Gián đoạn phản hồi

Môi trường: API Azure public, tài khoản demo.employee.a. Lượt đầu không nhận phản hồi đăng nhập trong thời hạn 45 giây. Tại KH-085, POST /api/orders/369/report trên đơn đã hủy không nhận được mã HTTP; ghi nhận khoảng 18,6 giây. Không ghi nhận 5xx, không có log máy chủ để xác định lớp gây lỗi.

Kỳ vọng: đăng nhập có kết quả xác định; đơn đã hủy bị từ chối báo sai bằng 409. Thực tế kiểm tra lại: Employee đăng nhập được; RT-002 trả 409 với thông báo chỉ có thể báo sai đơn đã hoàn tất. Trạng thái theo dõi: không còn tái hiện trong lần kiểm tra lại, chưa xác nhận nguyên nhân.

Ảnh hưởng cần xem xét: người dùng không biết yêu cầu đã hoàn tất hay chưa khi phản hồi bị mất. Mức độ sản phẩm chưa xác định; ưu tiên điều tra P2 là đề xuất. Không kết luận lỗi Azure SQL AutoPause hoặc lỗi mạng từ một lần timeout.



## 4 Quy trình quản lý lỗi

Khi nhận kết quả T07, đối chiếu ca kiểm thử và phiên bản. Mỗi bug mới cần mã riêng, vai trò, môi trường, tiền điều kiện, payload hoặc dữ liệu, bước tái hiện, kỳ vọng, thực tế, mức độ, ưu tiên và minh chứng. Kiểm tra lỗi trùng trước khi tạo bản ghi mới.

| Trạng thái | Điều kiện chuyển |
| --- | --- |
| Mới | Đã có bước tái hiện và minh chứng |
| Đã xác nhận | Nhóm tái hiện và chấp nhận sai lệch so với yêu cầu |
| Đang xử lý | Có người phụ trách và phương án |
| Chờ kiểm thử lại | Có bản sửa với SHA hoặc release ID |
| Đóng | Kiểm tra lại đạt và có xác nhận review |
| Mở lại | Bản sửa chưa đạt hoặc hồi quy |

Mức độ mô tả tác động: Critical nếu chặn nghiệp vụ cốt lõi hoặc vi phạm dữ liệu nghiêm trọng; Major nếu một luồng quan trọng sai nhưng có cách tránh; Minor nếu tác động cục bộ. Ưu tiên là thứ tự sửa theo rủi ro và nguồn lực, không tự đồng nhất với mức độ. Nhóm cần phê duyệt quy ước trước khi áp dụng chính thức.

## 5 Kiểm tra lại và tài liệu bàn giao

Với KH-085, giữ nguyên bản ghi gốc để không xóa lịch sử. effective-results.csv nối KH-085 với RT-002 và hiển thị kết quả mới nhất. Nhật ký initial-attempt và rate-limited-attempt là các lần chuẩn bị, không cộng vào mẫu số 108 của dashboard.

Bàn giao: bug-and-incident-register.csv, results.json, retest-and-web.json, effective-results.csv và runner. Kết quả HTTP mã 400/403/409 chỉ được tính đạt khi đó là mã kỳ vọng cho ca âm; không coi mọi HTTP 4xx là lỗi.

Còn chờ: nhật ký T07 chính thức, lỗi phát sinh mới, bản sửa cần retest và review nhóm trưởng. Không có căn cứ ghi task đã nghiệm thu hoặc toàn hệ thống không có lỗi.


## Cập nhật bàn giao 29/11/2026 · KAN-7

Đối chiếu ngày 29/11/2026: T01 (KAN-1) hiện Done; tài liệu T01 cập nhật 28/11 xác định P01–P08. Đây là đối chiếu tài liệu và Jira, không phải chạy lại kiểm thử ngày 22/11. 127 Passed trong T01 là bộ local .NET 10.0.403 / BranchFlow_Test của Thuận; không cộng vào 108 kiểm tra HTTP/API và Web của Khang, không suy ra kết quả giao diện hoặc bản Azure hiện tại.

KAN-6/T07 vẫn To Do và thư mục nhiệm vụ chưa có sản phẩm khi kiểm tra ngày 29/11. Sổ hiện có ghi sự cố KH-ENV-01 cùng kết quả kiểm tra lại, chưa có lỗi sản phẩm xác nhận. Giữ nguyên log gốc, không đổi timeout thành lỗi nghiệp vụ và không tạo bug chỉ để có số liệu.

Khi nhận T07, nhập mã test case, phiên bản, môi trường, bước tái hiện, expected/actual, severity, người xử lý, bằng chứng và retest/regression theo mẫu hiện có. Quan sát Walkthrough chưa được họp xác nhận vẫn là câu hỏi. Chưa có bản sửa được bàn giao để retest.

Bài tập kho ghi một integration test đạt bao phủ nhiều tình huống; không tách thành năm ca đạt. Kết quả local 127 của T01 là nguồn riêng và chỉ được dùng sau khi đối chiếu TRX, môi trường và phạm vi.
