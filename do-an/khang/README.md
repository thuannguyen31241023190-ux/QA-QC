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
| P01 | Xác nhận phiên bản deploy hiện tại và đối chiếu điều kiện T01 | Chờ xác nhận |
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

Đã đọc được Jira qua phiên trình duyệt đăng nhập ngày 29/11; trạng thái bàn giao thực tế xem delivery-links.json. Không tự đánh dấu Hoàn thành khi còn đầu vào phụ thuộc hoặc chưa có review. Mẫu báo cáo từng task trong report-drafts.json nêu rõ sản phẩm, bằng chứng và phần còn chờ để đối chiếu khi cập nhật Jira.


## Mở sản phẩm

Mở dashboard.html trực tiếp bằng trình duyệt. Tài liệu DOCX và bản Markdown ở documents. Hồ sơ BT07 ở bai-tap/walkthrough/khang. Dữ liệu nguồn ở evidence/2026-11-22; không chứa mật khẩu hoặc token.

## Lặp lại kiểm tra

Runner check_public.py cần biến môi trường BRANCHFLOW_DEMO_PASSWORD. Runner tạo một đơn giả lập và hủy đúng đơn đó; đọc hướng dẫn T06 và xác nhận môi trường trước khi chạy. Không chạy seed/reset public. Bộ nguyên bản và retest được giữ riêng.


## Đối chiếu Jira 29/11/2026

Đối chiếu ngày 29/11/2026: T01 (KAN-1) hiện Done; tài liệu T01 cập nhật 28/11 xác định P01–P08. Đây là đối chiếu tài liệu và Jira, không phải chạy lại kiểm thử ngày 22/11. 127 Passed trong T01 là bộ local .NET 10.0.403 / BranchFlow_Test của Thuận; không cộng vào 108 kiểm tra HTTP/API và Web của Khang, không suy ra kết quả giao diện hoặc bản Azure hiện tại.

Các tài liệu trong documents đã bổ sung điều kiện từng nhiệm vụ. Xem delivery-links.json để tra thư mục nhiệm vụ và trạng thái bàn giao.


# Bàn giao Khang · SQA/QC BranchFlow · 29/11/2026

Năm tài liệu T06, T08, T11, T13, T18 và dashboard đã lưu trong thư mục Drive từng nhiệm vụ. Jira KAN-5, KAN-7, KAN-9, KAN-12, KAN-15 có báo cáo bàn giao và đang In Progress; chưa Done do các điều kiện/đầu vào còn thiếu.

Gói BranchFlow_Khang_SQAQC_2026-11-29.zip chứa toàn bộ DOCX, Markdown, mã dashboard/runner, JSON/CSV minh chứng lịch sử 22/11, chuẩn bị BT07, ảnh bảng Jira và MANIFEST.sha256. Giải nén từ gốc repository sẽ giữ đường dẫn do-an/khang và bai-tap/walkthrough/khang. Không chứa mật khẩu hay token. Kết quả 108 kiểm tra demo không cộng với 127 local của T01; không phải nghiệm thu toàn hệ thống.

| Task | Jira | Tài liệu Drive |
|---|---|---|
| T06 | https://qaqcg7.atlassian.net/browse/KAN-5 | https://drive.google.com/file/d/1VsD3QHkxGKPiEatZqhFzRpe2xfYYfOwE/view |
| T08 | https://qaqcg7.atlassian.net/browse/KAN-7 | https://drive.google.com/file/d/1UIeq7REuuvYg44msOBj2sLIjIOCGhFR_/view |
| T11 | https://qaqcg7.atlassian.net/browse/KAN-9 | https://drive.google.com/file/d/1A6aKDdvBa_0qwXQ9hY196iBgWAclV7Hi/view |
| T13 | https://qaqcg7.atlassian.net/browse/KAN-12 | https://drive.google.com/file/d/1V-7qCg-1s59l_UUpdz4ao26tEyAqGE90/view |
| T18 | https://qaqcg7.atlassian.net/browse/KAN-15 | https://drive.google.com/file/d/1H8FDcH20nJHFUQVUifx-lWr-R-GITfeX/view |

Còn thiếu: xác nhận SHA Azure/DB/fixture/khôi phục; T07 của Thành; T09 của Thuần; review và retest khi có bản sửa; phiên Walkthrough thật. Không dùng build_handoff.py để ghi đè bản 29/11: script đó ghi nhận lần sinh hồ sơ ban đầu 22/11. Git CLI chưa đăng nhập; bản ZIP được chuẩn bị để lưu qua giao diện GitHub trên đúng nhánh riêng, không tuyên bố các commit local đã được push.


## Biên nhận cuối 29/11/2026

Đã gửi và đọc lại năm báo cáo đồ án trên webtask cùng báo cáo BT07, đồng bộ Đang làm. Jira có năm bình luận và In Progress. Chỉ mục GitHub đã commit 78eb0c2; file/commit local chưa push. Xem RECEIPT_2026-11-29.json. ZIP 454997 byte giữ nguyên để bảo toàn SHA đã công bố, phản ánh thời điểm trước các thao tác web cuối; biên nhận này ghi các thao tác sau đó.
