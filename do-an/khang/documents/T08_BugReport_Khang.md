# T08 Báo cáo lỗi và theo dõi kiểm tra lại

Bá Thành Chí Khang, Nhóm 7. Cập nhật 05/12/2026.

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

Môi trường: API Azure demo, vai trò Employee. Lượt đầu không nhận phản hồi đăng nhập trong thời hạn 45 giây. Tại KH-085, POST /api/orders/369/report trên đơn đã hủy không nhận được mã HTTP; ghi nhận khoảng 18,6 giây. Không ghi nhận 5xx, không có log máy chủ để xác định lớp gây lỗi.

Kỳ vọng: đăng nhập có kết quả xác định; đơn đã hủy bị từ chối báo sai bằng 409. Thực tế kiểm tra lại: Employee đăng nhập được; RT-002 trả 409 với thông báo chỉ có thể báo sai đơn đã hoàn tất. Trạng thái theo dõi: không còn tái hiện trong lần kiểm tra lại, chưa xác nhận nguyên nhân.

Ảnh hưởng cần xem xét: người dùng không biết yêu cầu đã hoàn tất hay chưa khi phản hồi bị mất. Mức độ sản phẩm chưa xác định; ưu tiên điều tra P2 là đề xuất. Không kết luận lỗi Azure SQL AutoPause hoặc lỗi mạng từ một lần timeout.



## 4 Quy trình quản lý lỗi

Khi nhận kết quả T07, đối chiếu ca kiểm thử và phiên bản. Mỗi bug mới cần mã riêng, vai trò, môi trường, tiền điều kiện, payload hoặc dữ liệu, bước tái hiện, kỳ vọng, thực tế, mức độ, ưu tiên và minh chứng. Kiểm tra lỗi trùng trước khi tạo bản ghi mới.

| Trạng thái | Điều kiện chuyển |
| --- | --- |
| Mới | Đã có bước tái hiện và minh chứng |
| Đã xác nhận | Nhóm tái hiện và chấp nhận sai lệch so với yêu cầu |
| Đang xử lý | Có người phụ trách và phương án |
| Chờ kiểm thử lại | Có bản sửa với mã bản phát hành |
| Đóng | Kiểm tra lại đạt và có xác nhận review |
| Mở lại | Bản sửa chưa đạt hoặc hồi quy |

Mức độ mô tả tác động: Critical nếu chặn nghiệp vụ cốt lõi hoặc vi phạm dữ liệu nghiêm trọng; Major nếu một luồng quan trọng sai nhưng có cách tránh; Minor nếu tác động cục bộ. Ưu tiên là thứ tự sửa theo rủi ro và nguồn lực, không tự đồng nhất với mức độ. Nhóm cần phê duyệt quy ước trước khi áp dụng chính thức.

## 5 Đối chiếu kết quả T07

Đợt T07 local ngày 29/11 có 47 ca, gồm 39 Pass, 0 Fail, 4 Blocked và 4 Not Run. Bộ tự động đi kèm có 126 đạt và 2 thất bại trên tổng số 128. Hai bài test thất bại cùng thuộc hồ sơ BUG-T07-01. Sổ T08 ghi riêng sự cố KH-ENV-01 và lỗi dữ liệu thử BUG-T07-01.

BUG-T07-01 xuất hiện trên BranchFlow_Test khi đồng hồ cố định của hai bài test dùng ngày 07/11, trước ngày hiệu lực phân công 10/11. Truy vấn trả tập rỗng. Nhật ký T07 ghi các ca kiểm tra quyền và doanh thu tương ứng đã đạt trong đợt chạy API. Minor và P3 là mức đề xuất, người sửa fixture chờ phân công.

BUG-T07-01 đang chờ bản sửa. Khi fixture có bản cập nhật, chạy lại hai bài test thất bại rồi chạy hồi quy quyền và doanh thu trên cùng cấu hình thử. Ghi bản phát hành, kết quả và minh chứng trước khi trình đóng.

## 6 Theo dõi KH-ENV-01 và bàn giao

KH-085 ghi nhận mất phản hồi lúc 17:55:03 ngày 22/11/2026 (UTC+7). RT-002 nhận 409 lúc 17:55:57 cùng ngày. Bản gốc giữ nguyên. Một lần kiểm tra lại đạt giúp xác nhận hành vi 409, còn nguyên nhân gián đoạn vẫn cần đối chiếu log. Khang theo dõi hồ sơ, đầu mối vận hành chờ xác nhận.

Sổ CSV ghi môi trường, bước thao tác, kỳ vọng, kết quả, tác động, ưu tiên và trạng thái của từng hồ sơ. Các quan sát Walkthrough tiếp tục chờ xác minh. Bản cập nhật 05/12 đề nghị nhóm rà soát phân loại và xác nhận người xử lý.

Nguồn đối chiếu [Kết quả gốc KH-085](https://drive.google.com/file/d/1ZVUa_Scz-Q7GmZyQrW8_rTOEaQlpiLJU/view) · [Retest RT-002](https://drive.google.com/file/d/16622T54o0JCKfB5_OjZJKWbZ_lwHubT0/view) · [Nhật ký T07](https://drive.google.com/file/d/1PeM4W7vDuJXivfh80AF5gD9Md6gleCje/view) · [TRX T07](https://drive.google.com/file/d/1hpcpWjbMTb_oOzAFKzsBvYnzy8EoB4Rc/view) · [Sổ T08](https://drive.google.com/file/d/1OuqKttrDeTBmaIcqkhftTlQfGJ_BeNcS/view)
