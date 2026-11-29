# T13 Dashboard kết quả kiểm tra BranchFlow

Người phụ trách Bá Thành Chí Khang • Nhóm 7 • Ngày tổng hợp 22/11/2026

Phạm vi là đồ án SQA/QC trên BranchFlow đã có MVP và đã triển khai. Kết quả dưới đây là kiểm tra kỹ thuật bằng HTTP/API và form Web trả HTML từ máy chủ, không phải nghiệm thu người dùng hoặc kiểm thử giao diện tương tác.

## 1 Kết quả tổng hợp

Dashboard dashboard.html là tệp độc lập, mở cục bộ, không gửi dữ liệu ra ngoài và không cần dịch vụ hosting. Nội dung nhúng từ dashboard-data.json. Có tìm kiếm, lọc nhóm, vai trò, kết quả và tải CSV theo bộ lọc.

| Chỉ số | Giá trị và cách hiểu |
| --- | --- |
| Kiểm tra chính HTTP API | 96 bản ghi KH-001 đến KH-096 |
| Lần đầu của bộ chính | 95 đạt, 1 gián đoạn phản hồi |
| Kết quả cuối của bộ chính | 96 đạt sau khi KH-085 được xác minh lại bằng RT-002 |
| Web qua HTTP | 12 kiểm tra bổ sung, đều đạt |
| Tổng mẫu kỹ thuật | 108 kiểm tra riêng biệt; 108 đạt theo kết quả cuối |
| Lỗi nghiệp vụ xác nhận | 0 trong phạm vi mẫu; không phải kết luận không có lỗi toàn hệ thống |
| Thời điểm chốt | 2026-11-22T10:56:04.902216+00:00 |
| SHA deploy | Chưa xác nhận; không dùng SHA source main làm SHA binary |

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



## 3 Quy tắc tính và đọc biểu đồ

Tổng 108 là các phép kiểm kỹ thuật, bao gồm kiểm tra mã HTTP và assertion trên dữ liệu trả về. Không gọi đây là 108 test case T05 được nhóm duyệt. Mỗi ID xuất hiện một lần trong bảng kết quả mới nhất. Một ca âm trả 403 hoặc 409 đúng kỳ vọng vẫn là PASS.

Tỷ lệ đạt bộ đã thực thi = Pass / (Pass + Fail). Chỉ số này không bao gồm ca NotRun hoặc Blocked. Với ca có gián đoạn, lần đầu vẫn nằm trong nhật ký gốc; bảng hiệu lực nối tới retest cụ thể. Hai lượt chuẩn bị đăng nhập và các bước tạo phiên phục vụ retest không cộng lại vào mẫu số.

Biểu đồ nhóm giúp nhận biết phân bố phép kiểm, không đo độ phủ yêu cầu. Dashboard luôn hiển thị giới hạn UI, T07, restore và kho ghi dữ liệu. Không có biểu đồ mức độ lỗi vì chưa có bug sản phẩm được xác nhận; số 0 không được hiển thị thành bảo đảm chất lượng toàn diện.

## 4 Cập nhật khi nhận kết quả T07

Nhận nhật ký chính thức có CaseId, RunId, RequirementId, phiên bản, môi trường, kết quả, thời điểm và đường dẫn minh chứng. Giữ các lần chạy trước; chỉ chọn lần hợp lệ cuối cho cùng ca và phiên bản. Không nhập kết quả local vào nhóm Azure public.

Cập nhật JSON/CSV nguồn rồi chạy lại build_handoff.py để sinh dashboard và tài liệu. Bổ sung đối chiếu dữ liệu với Thành trước khi dùng trong báo cáo cuối. Nếu có bug mới, liên kết mã bug và mức độ đã thống nhất; giữ sự cố môi trường tách khỏi lỗi sản phẩm.

## 5 Minh chứng và giới hạn

Tệp nguồn: results.json; retest-and-web.json; effective-results.csv; dashboard-data.json. Dữ liệu đơn: BF-DEMO-01-20261122-0001 ở BF-DEMO-01, đã hủy; doanh thu sau hủy bằng mức trước lượt thử.

Chưa hoàn tất: tích hợp T07 chính thức, UI tương tác và responsive, nhập xuất kho trên fixture riêng, thiết bị thật, tải và diễn tập khôi phục. Các phần này chưa được suy thành đạt từ kiểm tra HTTP. Dashboard là sản phẩm kỹ thuật đã tạo, còn cần nhóm review và cập nhật đầu vào để chốt T13.


## Cập nhật bàn giao 29/11/2026 · KAN-12

Đối chiếu ngày 29/11/2026: T01 (KAN-1) hiện Done; tài liệu T01 cập nhật 28/11 xác định P01–P08. Đây là đối chiếu tài liệu và Jira, không phải chạy lại kiểm thử ngày 22/11. 127 Passed trong T01 là bộ local .NET 10.0.403 / BranchFlow_Test của Thuận; không cộng vào 108 kiểm tra HTTP/API và Web của Khang, không suy ra kết quả giao diện hoặc bản Azure hiện tại.

Dashboard hiện là sản phẩm chạy cục bộ với dữ liệu lịch sử 22/11: 108 phép kiểm kỹ thuật có kết quả hiệu lực PASS sau retest; không phải tỷ lệ đạt của toàn bộ P01–P08 hoặc kết quả T07 được duyệt. Số liệu raw 95 PASS + một lỗi phản hồi trong 96 phép kiểm vẫn được giữ.

KAN-6/T07 và KAN-7/T08 chưa hoàn tất. Chưa có danh mục test case chính thức để xác định mẫu số Not Run/Blocked của toàn dự án; không tự đặt bằng 0 hoặc bịa số ca. Khi nhận đầu vào, phân tách theo đợt chạy, phiên bản, môi trường và nguồn; chỉ hợp nhất khi đã khử trùng mã ca.

Không cộng 127 local Passed của T01 và một integration test kho vào 108 demo. Chưa nhập dữ liệu local vào dashboard vì chưa đối chiếu từng ca TRX. HTML, CSV và JSON được bàn giao cùng nhau để kiểm tra nguồn.
