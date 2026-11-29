# T11 Đề xuất cải tiến chất lượng BranchFlow

Người phụ trách Bá Thành Chí Khang • Nhóm 7 • Ngày tổng hợp 22/11/2026

Phạm vi là đồ án SQA/QC trên BranchFlow đã có MVP và đã triển khai. Kết quả dưới đây là kiểm tra kỹ thuật bằng HTTP/API và form Web trả HTML từ máy chủ, không phải nghiệm thu người dùng hoặc kiểm thử giao diện tương tác.

## 1 Căn cứ và thứ tự ưu tiên

Đề xuất tập trung vào khả năng chứng minh kết quả, độ phủ kiểm thử và xử lý tình huống kết quả không xác định. Lượt kỹ thuật mới nhất xác minh 108 kiểm tra theo kết quả cuối cùng; chưa có lỗi nghiệp vụ được xác nhận. Vì T09 chưa được bàn giao, thứ tự dưới đây là đề xuất để nhóm duyệt, không phải kế hoạch đã cam kết.

| Mã | Hành động | Ưu tiên |
| --- | --- | --- |
| CI01 | Chốt phiên bản deploy và phạm vi | P1 trước nghiệm thu |
| CI02 | Bổ sung UI và các ca chưa chạy | P1 trước báo cáo cuối |
| CI03 | Chẩn đoán gián đoạn phản hồi | P2 |
| CI04 | Làm rõ gửi lại yêu cầu và idempotency | P2 sau thống nhất yêu cầu |
| CI05 | Làm rõ giới hạn lựa chọn ghi chú | P2 sau thống nhất yêu cầu |
| CI06 | Diễn tập khôi phục và bảo vệ fixture | P1 trước đóng T06 |
| CI07 | Chuẩn hóa dữ liệu thống kê và quản lý lỗi | P1 khi nhận T07 |

## 2 Những kết luận đã có căn cứ

Phân quyền trong mẫu thử đã chặn Employee và Admin Chi nhánh đọc kho ngoài BF-DEMO-01, chặn Owner thao tác quản trị và chặn vai trò khác Employee tạo đơn. Hệ thống từ chối dữ liệu sai, giữ snapshot giá, chặn báo sai trùng, chặn phiên bản sửa cũ, và loại đơn hủy khỏi doanh thu. Những hành vi này cần được giữ trong bộ hồi quy.

Khoảng trống có bằng chứng: SHA deploy hiện tại chưa được xác nhận trực tiếp; T01/T05/T07/T09 vẫn đang theo dõi; chưa có UI tương tác, kiểm kho ghi dữ liệu hoặc restore drill trong lượt hiện tại. Sự cố truy cập đã hết ở lượt kiểm tra lại nhưng nguyên nhân chưa xác minh.



## 3 Kế hoạch hành động và tiêu chí kiểm chứng

| Mã | Người dự kiến | Điều kiện xác minh |
| --- | --- | --- |
| CI01 | Thuận và vận hành đề xuất | Có SHA hoặc release ID, URL, ngày kiểm tra và quyết định T01 |
| CI02 | Thành phối hợp Khang đề xuất | Có ảnh hoặc trace UI; kiểm kho trên fixture riêng; truy vết T05 T07 |
| CI03 | Vận hành và lập trình viên đề xuất | Có log thời gian, mã liên hệ request và nguyên nhân được xác minh |
| CI04 | Nhóm tại Walkthrough | Quyết định nghiệp vụ; kiểm thử mất phản hồi trên môi trường riêng |
| CI05 | Thành cùng người trình bày | Đối chiếu MaxSelections với yêu cầu; ca phù hợp cấu hình |
| CI06 | Quản trị DB đề xuất | Restore trên bản sao có log và smoke test, không ghi đè DB chung |
| CI07 | Khang phối hợp Thành | Mã ca, lần chạy, trạng thái, nguồn và thời điểm đầy đủ; không đếm trùng retest |

## 4 Phân tích nguyên nhân ở mức được hỗ trợ

CI03: timeout có thể nằm ở đường truyền, máy chủ ứng dụng, phụ thuộc hoặc cơ sở dữ liệu. Đây là các giả thuyết để phân loại log, chưa phải kết luận. Đề nghị đối chiếu request timestamp với log App Service và SQL, thời gian truy vấn và tình trạng quota. Không thay đổi hạ tầng hay tăng gói dịch vụ trước khi có dữ liệu.

CI04: quan sát QS-09 của Thành trên commit tham chiếu 8f56909 nêu câu hỏi về gửi lại POST khi phản hồi bị gián đoạn. Cần thống nhất yêu cầu: cơ chế khóa gửi phía Web có đủ cho MVP hay cần khóa yêu cầu phía API. Chưa coi việc không có khóa idempotency trong DTO là bug đã được nhóm xác nhận.

CI05: QS-05 nêu khác biệt giữa MaxSelections và quy tắc một lựa chọn mỗi nhóm. Chỉ thay đổi sau khi xác nhận contract và dữ liệu hợp lệ. Không đưa nhóm ghi chú cấu hình khác vào DB dùng chung để chứng minh giả thuyết.



## 5 Nguồn lực và kiểm soát triển khai

CI01 và CI07 chủ yếu cần đối chiếu tài liệu và đồng bộ dữ liệu. CI02 cần máy có trình duyệt và fixture riêng. CI03 và CI06 cần người có quyền vận hành. CI04 và CI05 có thể cần thay đổi mã, migration hoặc test bổ sung sau khi yêu cầu được chốt. Chưa ước lượng effort hoặc chi phí khi chưa có người nhận và phạm vi chính thức.

Triển khai theo từng thay đổi độc lập, review trước khi hợp nhất, chạy lại các ca liên quan và bộ hồi quy cốt lõi. Với thay đổi dữ liệu hoặc hạ tầng, xác nhận backup và rollback trên đúng môi trường trước khi áp dụng. Không tự tăng quyền, đổi mật khẩu hoặc reset database để hoàn tất báo cáo.

## 6 Cách đánh giá hiệu quả

| Chỉ số | Cách tính và điều kiện |
| --- | --- |
| Tỷ lệ thực thi | Số ca có kết quả cuối cùng trên tổng ca thuộc phạm vi đã duyệt; ghi riêng NotRun và Blocked |
| Tỷ lệ đạt | Pass chia Pass cộng Fail; không đưa NotRun vào mẫu số; công bố cả số lượng |
| Khả năng truy vết | Số bản ghi có yêu cầu, ca, phiên bản và minh chứng trên tổng bản ghi được rà soát |
| Kiểm chứng khắc phục | Lỗi đã có bản sửa được retest đạt trên tổng lỗi đã nhận bản sửa; chưa có dữ liệu thì để không áp dụng |
| Khôi phục | Có kết quả restore và smoke test trên bản sao; không công bố RTO/RPO đạt khi chưa đo |

Nhóm phê duyệt mục tiêu và ngưỡng trước khi đo; không cam kết tăng hiệu quả hay giảm lỗi theo phần trăm khi chưa có baseline. Kết quả 108 kiểm tra không phải mức độ hoàn thành của cả 39 FR lịch sử.

Nguồn: evidence/2026-11-22/results.json, retest-and-web.json; tài liệu MVP tại https://github.com/TN13007/BranchFlow/tree/a7f0115b3fd8ac862bf6bceaa0c6ee6f420d6e76/docs/mvp-scope.md; quan sát chuẩn bị của Thành tại https://github.com/thuannguyen31241023190-ux/QA-QC/blob/nguyen-cong-thanh/bai-tap/walkthrough/ra-soat-luong-tao-don-thanh.md.


## Cập nhật bàn giao 29/11/2026 · KAN-9

Đối chiếu ngày 29/11/2026: T01 (KAN-1) hiện Done; tài liệu T01 cập nhật 28/11 xác định P01–P08. Đây là đối chiếu tài liệu và Jira, không phải chạy lại kiểm thử ngày 22/11. 127 Passed trong T01 là bộ local .NET 10.0.403 / BranchFlow_Test của Thuận; không cộng vào 108 kiểm tra HTTP/API và Web của Khang, không suy ra kết quả giao diện hoặc bản Azure hiện tại.

Các đề xuất trong tài liệu là kế hoạch dựa trên giới hạn bằng chứng, sự cố truy cập và khả năng tái lập; chưa được triển khai hay xác nhận hiệu quả. Người chủ trì, effort và mức ưu tiên là đề xuất để nhóm review.

KAN-7/T08 đã In Progress sau bàn giao; KAN-8/T09 vẫn To Do khi đối chiếu ngày 29/11. Thư mục T09 chưa có báo cáo. Cần Thuần bàn giao đánh giá T09 để liên kết nguyên nhân thực tế với từng đề xuất, chốt nguồn lực và ngưỡng đánh giá; không lấy giả định thay kết luận T09.
