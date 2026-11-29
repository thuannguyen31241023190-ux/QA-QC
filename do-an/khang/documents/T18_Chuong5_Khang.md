# Chương 5 Giải pháp cải tiến và kế hoạch triển khai

Người biên soạn Bá Thành Chí Khang • Nhóm 7 • Cập nhật 22/11/2026

## 5 1 Cơ sở lựa chọn giải pháp

BranchFlow được tái sử dụng từ đồ án môn Quản lý dự án và đã được triển khai làm đối tượng đánh giá chất lượng. Hoạt động của học phần SQA/QC tập trung vào xác minh yêu cầu, kiểm thử, ghi nhận lỗi, phân tích và đề xuất cải tiến. Chương này sử dụng kết quả kỹ thuật thực thi trên bản demo Azure cùng phạm vi MVP hiện hành để xây dựng kế hoạch cải tiến; các đề xuất cần được đối chiếu với đánh giá chất lượng T09 trước khi chốt báo cáo.

Lượt kiểm tra ngày 22/11/2026 có 96 phép kiểm HTTP/API và 12 phép kiểm form Web bằng HTTP. Bộ chính có 95 kết quả đạt ở lần đầu và một lần gián đoạn phản hồi. Kiểm tra lại của trường hợp đó trả 409 đúng kỳ vọng, đưa kết quả cuối của bộ kỹ thuật lên 108/108 đạt. Các phép kiểm gồm cả mã phản hồi và assertion, không thay thế bộ test case được nhóm duyệt hoặc nghiệm thu người dùng.

Lượt thử đã tạo một đơn tại BF-DEMO-01, đọc lại snapshot, báo sai, chặn báo sai trùng, sửa số ly có lý do, chặn phiên bản cũ, hủy đơn và đối chiếu doanh thu. Số tồn trước và sau bán không thay đổi, phù hợp quy tắc nhập xuất kho thủ công của MVP. Chưa có lỗi nghiệp vụ được xác nhận trong phạm vi mẫu này.

Giới hạn quan trọng là chưa xác nhận SHA deploy hiện tại, chưa có kết quả T07 và T09 chính thức, chưa kiểm thử giao diện tương tác, nhập xuất kho có ghi dữ liệu hoặc khôi phục trên bản sao. Do đó, ưu tiên đầu tiên là hoàn thiện khả năng truy vết và các bằng chứng còn thiếu, đồng thời duy trì các hành vi đã được xác minh.



## 5 2 Hoàn thiện quản lý phiên bản và bằng chứng

Mỗi lượt đánh giá cần gắn với một phiên bản có thể truy vết. Đề nghị người vận hành cung cấp release ID hoặc SHA từ hồ sơ deploy cùng URL Web/API và thời điểm phát hành. Mã nguồn main được đọc trong lần này ở SHA a7f0115b3fd8ac862bf6bceaa0c6ee6f420d6e76 chỉ là nguồn tham chiếu; không tự chứng minh binary Azure đang chạy tương ứng.

Nhóm trưởng xác nhận phạm vi T01 bằng danh sách luồng, vai trò, phiên bản và nội dung loại trừ. Test case và nhật ký thực thi cần tham chiếu mã yêu cầu đã được chốt. Tài liệu MVP lịch sử không được dùng để kết luận các chức năng bảng lương, điều chuyển, kiểm kê/duyệt hoặc dashboard nâng cao đã được kiểm thử.

Đề nghị dùng một cấu trúc bản ghi thống nhất gồm RequirementId, CaseId, RunId, môi trường, phiên bản, dữ liệu, kỳ vọng, thực tế, trạng thái, thời điểm và minh chứng. Với lỗi, bổ sung BugId và liên kết bản sửa. Giữ nguyên lần chạy trước, dùng bản ghi retest để cập nhật trạng thái hiệu lực thay vì sửa kết quả gốc.

Điều kiện kiểm chứng là một người khác có thể lấy đúng phiên bản, tài khoản thử, dữ liệu và runner để lặp lại phép kiểm, đối chiếu kết quả và giải thích vì sao ca đạt, không đạt hoặc bị chặn. Chưa đặt mục tiêu phần trăm về truy vết khi danh mục ca chính thức chưa được nhóm xác nhận.

## 5 3 Bổ sung độ phủ kiểm thử

Cần bổ sung UI tương tác trên trình duyệt thật, đặc biệt thao tác giỏ hàng, giới hạn topping, báo sai, sửa/hủy và đăng nhập lại sau gián đoạn. Ghi viewport, phiên bản trình duyệt và ảnh hoặc trace cho từng luồng. HTML trả từ máy chủ và form HTTP không đủ chứng minh các nút tương tác Blazor hoạt động đúng hoặc giao diện trên điện thoại không bị che khuất.



Với kho, bộ hiện tại chỉ đọc tồn và đối chiếu bán hàng không tự trừ nguyên liệu. Nhập xuất hợp lệ, xuất vượt tồn và xung đột phiên bản cần fixture riêng, số dư trước/sau và lịch sử giao dịch. Không thay đổi dữ liệu tồn dùng chung chỉ để tăng số ca đạt. Cần phối hợp Thành đưa các ca này vào T05/T07 và xác định điều kiện dọn dữ liệu.

Phân quyền cần tiếp tục mở rộng theo dữ liệu đủ điều kiện, như đơn của một Employee khác cùng chi nhánh, tài khoản bị khóa hoặc phân công hết hiệu lực. Lượt thử với bốn vai trò không tự bao phủ toàn bộ tổ hợp tài khoản và trạng thái. Không tạo người dùng hoặc thay quyền trên môi trường chung khi chưa có kế hoạch fixture.

## 5 4 Xử lý gián đoạn và làm rõ hợp đồng nghiệp vụ

Sự cố KH-ENV-01 ghi nhận không nhận phản hồi ở đăng nhập ban đầu và một yêu cầu báo sai trên đơn đã hủy. Kiểm tra lại thành công nhưng chưa có log máy chủ để xác định nguyên nhân. Đề xuất đối chiếu thời điểm request với log App Service và phụ thuộc, ghi request ID, timeout phía client và tình trạng truy vấn. Chưa có cơ sở kết luận do AutoPause hoặc đề nghị nâng cấu hình trả phí.

Quan sát QS-09 của Thành đặt câu hỏi về gửi lại yêu cầu tạo đơn khi mất phản hồi sau commit. Nhóm cần quyết định yêu cầu MVP và cơ chế xử lý kết quả chưa xác định. Có thể cân nhắc khóa gửi ở Web, kiểm tra lịch sử trước khi tạo lại hoặc idempotency key phía API; lựa chọn cụ thể phụ thuộc rủi ro và effort được duyệt. Cần thử nghiệm mất phản hồi trên môi trường riêng trước khi kết luận cơ chế hiện tại không đạt.

Quan sát QS-05 về MaxSelections cũng cần đối chiếu yêu cầu trước khi sửa. Nếu nghiệp vụ luôn giới hạn một ghi chú mỗi nhóm, chuẩn hóa contract và cấu hình để tránh cách hiểu khác nhau. Nếu cho phép nhiều lựa chọn, cần sửa validation, giao diện và kiểm thử đồng bộ. Nội dung này là đề xuất làm rõ, chưa phải kết quả sửa lỗi đã thực hiện.



## 5 5 Kế hoạch triển khai theo điều kiện

| Giai đoạn | Công việc và đầu ra | Điều kiện chuyển |
| --- | --- | --- |
| A Chốt đầu vào | Xác nhận T01, SHA deploy, nguồn dữ liệu T07/T09 và quyền dùng fixture | Có xác nhận của nhóm trưởng và vận hành |
| B Bổ sung minh chứng | Chạy UI, các ca kho và phân quyền còn thiếu; đối chiếu timeout | Có dữ liệu và log truy vết được |
| C Thống nhất thay đổi | Rà soát QS-05, QS-09 trong Walkthrough; quyết định phạm vi sửa | Có quyết định, người nhận, effort và rollback |
| D Thực hiện và hồi quy | Thay đổi độc lập qua review; retest và chạy lại ca liên quan | Kết quả đạt trên đúng release; review xác nhận |
| E Chốt hồ sơ | Cập nhật dashboard, Chương 5, danh mục lỗi và bàn giao | Các giới hạn còn lại được công khai và chấp thuận |

Giai đoạn A và B nên hoàn thành trước khi chốt báo cáo theo mốc nhóm 06/12/2026. Đây là thứ tự đề xuất, không tự phân công hoặc cam kết thời lượng cho thành viên khác. Phiên Walkthrough hiện dự kiến 08:00 ngày 17/12/2026 là mốc bài tập riêng; cần nhóm xác nhận thời hạn học phần, không mặc định kéo dài hạn đồ án.

Khang tổng hợp môi trường, lỗi, dashboard và Chương 5. Thành cung cấp ca và nhật ký; Thuần cung cấp đánh giá; nhóm trưởng chốt phạm vi, ưu tiên và review. Người vận hành chịu trách nhiệm bằng chứng deploy và khôi phục. Các vai trò phối hợp này là đề xuất theo phân công hiện có, chưa thay thế sự nhận việc thực tế.

## 5 6 An toàn dữ liệu và khả năng khôi phục

Bảo toàn dữ liệu demo dùng chung. Ghi mã đối tượng tạo mới, dùng lý do kiểm thử rõ ràng và chỉ dọn đúng fixture của lượt chạy. Đơn 369 được hủy để loại khỏi doanh thu nhưng giữ lịch sử. Không reset DB, đổi mật khẩu dùng chung hoặc ghi đè danh mục để thuận tiện chạy test.

Trước thay đổi có rủi ro, chủ DB xác minh backup/PITR và diễn tập restore vào DB riêng. Bằng chứng cần có thời điểm backup, điểm phục hồi, tên bản sao, kết quả kiểm tra toàn vẹn và smoke test. Chỉ công bố thời gian khôi phục hoặc mức mất dữ liệu sau khi đo; quy trình viết sẵn chưa chứng minh đã restore thành công.



## 5 7 Theo dõi và đánh giá hiệu quả

| Chỉ số | Định nghĩa | Lưu ý |
| --- | --- | --- |
| Tỷ lệ thực thi | Ca có kết quả trên tổng ca đã duyệt | Công bố riêng NotRun và Blocked |
| Tỷ lệ đạt | Pass chia Pass cộng Fail | Đếm kết quả hiệu lực, giữ lịch sử retest |
| Lỗi còn mở | Bug xác nhận chưa đóng theo mức độ | Không cộng nghi vấn đọc mã hoặc lỗi runner |
| Retest bản sửa | Bản sửa đã kiểm tra lại đạt trên tổng bản sửa nhận được | Chưa có bản sửa thì để không áp dụng |
| Truy vết | Bản ghi có đủ yêu cầu, phiên bản và minh chứng | Đối chiếu toàn bộ mẫu đã thống nhất |
| Khôi phục | Kết quả restore và smoke test trên bản sao | Không có phép đo thì không ghi đạt RTO RPO |

Baseline hiện tại chỉ mô tả mẫu kỹ thuật ngày 22/11. Khi có kết quả T07 và đánh giá T09, nhóm cần đối chiếu cách tính trước khi ghép vào báo cáo cuối. Không cộng 108 phép kiểm với các số lần chạy test lịch sử hoặc các lượt responsive của môn trước để tạo tổng số ca mới.

Việc triển khai được xem xét hoàn tất theo từng đề xuất khi có đầu ra, kiểm tra lại, người review và quyết định chấp nhận. Cải tiến được đề xuất trong chương này chưa phải tính năng đã triển khai hoặc hiệu quả đã đạt. Các giới hạn chưa kiểm thử cần tiếp tục xuất hiện trong kết luận chất lượng.

## Nguồn đối chiếu

Nhóm BranchFlow (2026), Phạm vi MVP, mã nguồn tham chiếu a7f0115b3fd8ac862bf6bceaa0c6ee6f420d6e76, https://github.com/TN13007/BranchFlow/tree/a7f0115b3fd8ac862bf6bceaa0c6ee6f420d6e76/docs/mvp-scope.md.

Nhóm 7 (2026), Nhật ký kiểm tra kỹ thuật ngày 22/11, results.json, retest-and-web.json và effective-results.csv, kèm bộ sản phẩm bàn giao.

Nguyễn Công Thành (2026), Rà soát yêu cầu và mã luồng tạo đơn, quan sát chuẩn bị BT06 trên commit 8f56909e3088f2d9712ef65f5ddaab11275d64ea, https://github.com/thuannguyen31241023190-ux/QA-QC/blob/nguyen-cong-thanh/bai-tap/walkthrough/ra-soat-luong-tao-don-thanh.md.


## Cập nhật bàn giao 29/11/2026 · KAN-15

Đối chiếu ngày 29/11/2026: T01 (KAN-1) hiện Done; tài liệu T01 cập nhật 28/11 xác định P01–P08. Đây là đối chiếu tài liệu và Jira, không phải chạy lại kiểm thử ngày 22/11. 127 Passed trong T01 là bộ local .NET 10.0.403 / BranchFlow_Test của Thuận; không cộng vào 108 kiểm tra HTTP/API và Web của Khang, không suy ra kết quả giao diện hoặc bản Azure hiện tại.

Chương 5 hiện là bản dự thảo có giải pháp, căn cứ, ưu tiên đề xuất, nguồn lực, cách đo và giới hạn. Không mô tả các giải pháp là đã triển khai hoặc đã cải thiện chất lượng khi chưa có phép đo sau thay đổi.

Còn cần T07, T08, T09 và ý kiến review T11/T13 để chốt giải pháp theo kết quả đánh giá. T01 đã Done giúp cố định P01–P08, nhưng không thay đầu vào T09. Trước tích hợp báo cáo cuối, đối chiếu mã bảng/hình, số liệu và thuật ngữ với người tổng hợp; giữ 108 kiểm tra demo tách bộ 127 local của T01.
