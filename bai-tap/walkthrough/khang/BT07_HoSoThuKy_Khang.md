# BT07 Hồ sơ thư ký Walkthrough luồng tạo đơn

Bá Thành Chí Khang • Nhóm 7 • Chuẩn bị ngày 22/11/2026

## 1 Trạng thái hồ sơ

Đã chuẩn bị mẫu biên bản, sổ vấn đề và quy trình theo dõi dựa trên kế hoạch BT04 và phần rà soát BT06 của Thành. Chưa có phiên thực tế, người tham dự, ý kiến hoặc kết luận nhóm để ghi vào biên bản. BT07 chưa thể đóng ở thời điểm này.

| Thông tin dự kiến | Nội dung |
| --- | --- |
| Lịch | 08:00 ngày 17/12/2026 giờ Việt Nam; cần xác nhận |
| Nền tảng và link | Chưa xác nhận |
| Điều phối | Nguyễn Đặng Hòa Thuận |
| Trình bày | Nguyễn Phước Thuần |
| Rà soát | Nguyễn Công Thành |
| Thư ký | Bá Thành Chí Khang |
| Phiên bản chuẩn bị | 8f56909e3088f2d9712ef65f5ddaab11275d64ea |
| Đối chiếu trước phiên | main hiện đọc ở a7f0115b3fd8ac862bf6bceaa0c6ee6f420d6e76; chưa thay phiên bản đã chọn cho Walkthrough |

## 2 Chuẩn bị trước phiên

Nhận xác nhận lịch, nền tảng, phạm vi và phiên bản từ người điều phối. Đọc kế hoạch và 18 mục W01 đến W18. Chuẩn bị sổ QS-01 đến QS-09 và CH-01 đến CH-06 của Thành. Giữ chúng ở trạng thái quan sát/câu hỏi, không đánh dấu checklist đạt trước phiên.

Không đưa mật khẩu, token hoặc dữ liệu thật vào chia sẻ màn hình, bản ghi và ảnh. Nếu phiên được ghi âm/ghi hình, nhóm thống nhất cách lưu và người được truy cập. Tài liệu biên bản không tự xác nhận sự tham dự từ phân công dự kiến.



## 3 Mẫu biên bản để điền trong phiên

| Trường | Ghi nhận thực tế |
| --- | --- |
| Bắt đầu và kết thúc | Chưa có |
| Hình thức và liên kết | Chưa có |
| Người tham dự và vai trò thực tế | Chưa có |
| Phiên bản tài liệu và mã | Chưa xác nhận trong phiên |
| Tình huống tạo đơn hợp lệ | Chưa diễn ra |
| Tình huống quyền và dữ liệu sai | Chưa diễn ra |
| Tình huống lỗi lưu và gửi lại | Chưa diễn ra |
| Ý kiến và quyết định nhóm | Chưa có |
| Mã vấn đề được chấp nhận | Chưa có |
| Người xử lý và hạn thống nhất | Chưa có |
| Minh chứng và vị trí | Chưa có |
| Người kiểm tra biên bản | Chưa xác nhận |

## 4 Sổ vấn đề chuẩn bị

| Quan sát | Checklist | Nội dung thảo luận |
| --- | --- | --- |
| QS-01 | W03 | Claim sub và kiểm tra danh tính |
| QS-02 | W04 | Body null và kiểm tra phòng thủ tầng dịch vụ |
| QS-03 | W05 W15 | Kiểm tra cấu trúc trước khi mở giao dịch |
| QS-04 | W08 | Ngưỡng số lượng và tính duy nhất ProductSizeId |
| QS-05 | W10 | Quy tắc MaxSelections của ghi chú |
| QS-06 | W12 | Thông điệp tràn số và tính lại tổng |
| QS-07 | W15 | Rollback khi lỗi kết nối |
| QS-08 | W16 | Xử lý ngoại lệ và thông tin trả ra |
| QS-09 | W17 | Gửi lại yêu cầu khi mất phản hồi |

Mỗi dòng trong so-van-de-chuan-bi.csv giữ nguồn phiên bản và trạng thái chờ thảo luận. Các cột quyết định, người nhận, hạn và kết quả kiểm chứng để trống cho dữ liệu thực tế. Không nhận các quan sát này là lỗi mới do Khang phát hiện.



## 5 Cách ghi và theo dõi trong phiên

Ghi thời điểm và người phát biểu khi có ý kiến; gắn từng vấn đề với vị trí mã, phiên bản và checklist. Phân biệt câu hỏi, quan sát và lỗi được xác nhận. Khi nhóm thống nhất, ghi quyết định và người nhận thực tế; chỉ ghi hạn khi người nhận và điều phối đã chốt.

Cuối phiên, đọc lại danh sách quyết định để người tham dự xác nhận. Không tự suy diễn sự im lặng là chấp thuận. Sau phiên, gửi bản biên bản để kiểm tra, lưu chỉnh sửa và liên kết thay đổi có thật. Với vấn đề cần kiểm thử, tạo yêu cầu kiểm chứng riêng có môi trường và bằng chứng.

## 6 Điều kiện hoàn tất BT07

Có phiên thật, thời gian và danh sách tham dự thực tế; có nội dung đã rà soát, ý kiến/quan sát, quyết định hoặc câu hỏi chưa giải quyết; sổ vấn đề có người xử lý và trạng thái theo thống nhất; có minh chứng phù hợp và review biên bản. Việc chuẩn bị đầy đủ biểu mẫu chưa thay thế các điều kiện này.

Các câu hỏi cần chốt trước phiên: giữ hay đổi commit tham chiếu; mối quan hệ giữa lịch 17/12 và hạn học phần; nền tảng, link họp và tài liệu đã gửi. Nội dung kỹ thuật lấy từ phần rà soát của Thành gồm CH-01 đến CH-06, không tự điền câu trả lời.

Nguồn: kế hoạch và checklist BT04 đã được duyệt phần chuẩn bị; bản rà soát BT06 của Thành ngày 21/11/2026. Báo cáo này không xác nhận đã tổ chức họp hoặc ghi nhận mức đóng góp đã hoàn thành.
