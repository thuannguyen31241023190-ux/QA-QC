# T02 — Thu thập yêu cầu và tiêu chí chất lượng BranchFlow

**Mã Jira:** KAN-2  
**Người phụ trách:** Nguyễn Phước Thuần  
**Hạn nội bộ:** 21/11/2026  
**Phiên bản:** 0.1 — Bản nháp để rà soát  
**Ngày lập:** 29/11/2026  
**Trạng thái:** Chưa được nhóm trưởng/PCG xác nhận; chưa phải kết luận nghiệm thu phần mềm.

## 1. Mục tiêu và nguyên tắc

Tài liệu chuẩn hóa yêu cầu chức năng (FR), yêu cầu phi chức năng (NFR) và tiêu chí có thể kiểm chứng cho đồ án SQA/QC BranchFlow. Mỗi yêu cầu cần có mã, nguồn, phạm vi áp dụng, vai trò liên quan, điều kiện chấp nhận và phương pháp thu thập bằng chứng.

Cần phân biệt:
- **Yêu cầu/phạm vi:** điều hệ thống được kỳ vọng thực hiện theo tài liệu đã thống nhất.
- **Tiêu chí chấp nhận:** điều kiện quan sát hoặc đo được để kết luận một yêu cầu đạt hay không đạt.
- **Kết quả kiểm thử:** bằng chứng thực tế trên một phiên bản, môi trường và bộ dữ liệu cụ thể.

Không suy ra phần mềm đã triển khai hoặc đạt yêu cầu chỉ vì yêu cầu xuất hiện trong tài liệu, backlog, thiết kế, prototype hoặc mã nguồn. Không tự tạo số liệu Pass/Fail, lỗi, thời gian phản hồi, người tham gia UAT hoặc xác nhận phê duyệt.

## 2. Cơ sở và thứ tự ưu tiên nguồn

| Nguồn | Cách sử dụng | Giới hạn |
|---|---|---|
| Requirement List v1.0.xlsx — Functional Requirements và Non-functional Requirements | Baseline yêu cầu gốc FR-01–FR-39 và NFR-01–NFR-08; giữ mã và tiêu chí ban đầu | Ưu tiên gốc không tự quyết định phạm vi MVP hiện hành |
| BranchFlow/docs/mvp-scope.md, phạm vi đến 26/11/2026 | Nguồn chính để phân biệt yêu cầu giữ lại, làm rõ và hoãn trong MVP | Phạm vi demo nội bộ; không thay thế biên bản phê duyệt hoặc nghiệm thu bên ngoài |
| BranchFlow_NguCanhChung.md, cập nhật 18/11/2026 | Bối cảnh học phần, vai trò và nguyên tắc sử dụng nguồn | Ưu tiên tài liệu phạm vi mới hơn khi có khác biệt |
| BranchFlow_ProductBacklog_RTM_Tuan2.xlsx và báo cáo tuần 3 | Tham chiếu truy vết yêu cầu–use case–backlog–WBS và thiết kế | Tài liệu lịch sử có payroll/transfer/stocktake; mapping không chứng minh chức năng đã chạy |
| Kế hoạch SQA của bài tập học phần | Tham khảo hoạt động QA, review, kiểm thử, biểu mẫu và lưu minh chứng | Cần đối chiếu nội dung bản đã được nhóm trưởng xác nhận; không coi là kết quả kiểm thử đồ án |

**Thứ tự xử lý khi nguồn mâu thuẫn:** phạm vi MVP cập nhật đến 26/11 → yêu cầu đã được nhóm xác nhận và Change Log → Requirement List gốc → tài liệu thiết kế/backlog lịch sử. Mọi thay đổi phạm vi phải được ghi nhận.

Nguồn phạm vi hiện hành: [BranchFlow — docs/mvp-scope.md](https://github.com/TN13007/BranchFlow/blob/main/docs/mvp-scope.md).  
Kho tài liệu đồ án: [QA-QC — Nhóm 7](https://github.com/thuannguyen31241023190-ux/QA-QC).  
Thư mục bàn giao T02: [Google Drive — T02](https://drive.google.com/drive/folders/1_CNuU12wy4xCAGxevGnvZzExKJ7i9fyX).

## 3. Baseline MVP hiện hành

Phạm vi MVP trong mã nguồn được ghi nhận đến ngày 26/11/2026. Đây là phạm vi demo học thuật, không chứng minh kết quả triển khai hoặc nghiệm thu public.

### 3.1. Vai trò và phạm vi dữ liệu

| Vai trò | Quyền trong phạm vi MVP |
|---|---|
| Owner | Xem chi nhánh, Admin phụ trách, nhân viên, đơn hàng, tồn kho và doanh thu toàn chuỗi; không sửa dữ liệu nghiệp vụ |
| Admin Tổng | Quản lý chi nhánh, tài khoản, phân công, menu và giá dùng chung; quản lý kho, đơn và doanh thu toàn chuỗi theo phạm vi |
| Admin Chi nhánh | Sửa hồ sơ nhân viên trong chi nhánh được giao; bật/tắt món và topping tại chi nhánh; quản lý kho, đơn và doanh thu trong phạm vi được giao |
| Employee | Tạo đơn, xem đơn và báo sai trên đơn đã hoàn tất do chính mình tạo; xem kho chi nhánh và nhập/xuất khi được cấp quyền |

Mỗi chi nhánh có tối đa một quản lý đang hiệu lực. Admin Tổng thực hiện phân công; một Admin Chi nhánh có thể được giao nhiều chi nhánh. Employee đang có phân công không được điều chuyển sang chi nhánh khác trong MVP hiện hành.

### 3.2. Phân loại 39 yêu cầu chức năng gốc

Theo docs/mvp-scope.md, 39 FR được phân loại lại như sau. Việc phân loại phục vụ phạm vi kiểm thử, không xóa hoặc đổi mã FR gốc.

| Trạng thái | Mã FR | Số lượng |
|---|---|---:|
| Giữ lại | FR-01–FR-05, FR-08–FR-15, FR-17–FR-18, FR-22–FR-23, FR-27–FR-28, FR-33 | 20 |
| Làm rõ theo MVP | FR-06–FR-07, FR-16, FR-19–FR-21, FR-25–FR-26, FR-34–FR-35, FR-38 | 11 |
| Hoãn khỏi MVP | FR-24, FR-29–FR-32, FR-36–FR-37, FR-39 | 8 |
| **Tổng** | **FR-01–FR-39** | **39** |

### 3.3. Quy tắc nghiệp vụ đã làm rõ

1. **Menu và giá:** giá đơn được lấy từ dữ liệu trong cơ sở dữ liệu tại thời điểm tạo đơn. Mỗi ly được chọn tối đa ba phần cho từng topping. Không tạo đơn với món/topping không còn được bán tại chi nhánh.
2. **Đơn hàng:** Employee tạo đơn trong chi nhánh được phân công. Xác nhận thành công phải lưu mã đơn, chi nhánh, người tạo, chi tiết món và tổng tiền. Lỗi lưu không được để lại đơn thiếu dữ liệu.
3. **Báo sai đơn:** chỉ báo sai đơn đã hoàn tất do chính Employee tạo trong chi nhánh còn được phân công. Mỗi đơn chỉ có một báo cáo đang chờ. Gửi báo sai không đổi trạng thái đơn và không làm thay đổi doanh thu.
4. **Xử lý báo sai:** Admin Chi nhánh xem hàng chờ trong phạm vi quản lý, sửa số lượng hoặc hủy đơn. Thao tác sửa/hủy phải có lý do và lịch sử. Sau xử lý, báo cáo rời hàng chờ; lý do gần nhất vẫn xem được. Đơn đã hủy không được mở lại.
5. **Kho:** nhập/xuất thủ công; lưu nhất quán số tồn và lịch sử giao dịch; chặn tồn âm. Bán hàng không tự động trừ nguyên liệu.
6. **Doanh thu:** chỉ tính đơn ở trạng thái Thành công và loại trừ đơn Đã hủy. Gửi báo sai không đổi trạng thái đơn hoặc doanh thu; sau khi Admin sửa/hủy, doanh thu phản ánh dữ liệu đơn đã xử lý. Báo cáo phải xác định rõ chi nhánh và ngày theo múi giờ Việt Nam.

## 4. Yêu cầu chức năng và tiêu chí chấp nhận

Các tiêu chí dưới đây là cách kiểm chứng đề xuất dựa trên Requirement List và phần làm rõ MVP. Chỉ ghi “Đạt” sau khi chạy kiểm thử trên phiên bản xác định và lưu bằng chứng.

### 4.1. Yêu cầu giữ lại

| Mã | Yêu cầu rút gọn | Tiêu chí chấp nhận có thể kiểm chứng |
|---|---|---|
| FR-01 | Đăng nhập bằng tài khoản/mật khẩu | Tài khoản hợp lệ vào đúng vai trò; thông tin sai không được xác thực |
| FR-02 | Phân quyền bốn vai trò | Mỗi vai trò chỉ thực hiện thao tác được cấp; thao tác trái quyền bị từ chối |
| FR-03 | Giới hạn dữ liệu theo vai trò/chi nhánh | Owner chỉ đọc toàn hệ thống; Admin Tổng có phạm vi toàn chuỗi; Admin Chi nhánh/Employee bị giới hạn theo phân công; thử truy cập chéo chi nhánh phải bị từ chối ở server |
| FR-04 | Đăng xuất | Sau đăng xuất, trang/chức năng cần xác thực không còn truy cập được bằng phiên đã kết thúc |
| FR-05 | Admin Chi nhánh xem chi nhánh được giao | Danh sách và chi tiết chỉ chứa chi nhánh đang được cấp quyền |
| FR-08 | Owner xem chi nhánh và nhân viên | Owner xem dữ liệu toàn hệ thống nhưng không có thao tác tạo/sửa/xóa |
| FR-09 | Admin Tổng quản lý sản phẩm chung | Thêm/xem/sửa/ngừng bán; sản phẩm ngừng bán không được đưa vào menu chi nhánh |
| FR-10 | Quản lý size và giá chuẩn | Size và giá chuẩn hiển thị đúng theo dữ liệu đã lưu |
| FR-11 | Quản lý topping và giá cộng thêm | Topping hợp lệ hiển thị đúng giá cộng thêm |
| FR-12 | Admin Chi nhánh bật/tắt món theo chi nhánh | Trạng thái ở chi nhánh A không làm đổi trạng thái ở B; Employee không chọn món đã tắt tại chi nhánh hiện tại |
| FR-13 | Employee xem menu theo chi nhánh | Menu, size, topping, giá và trạng thái bán khớp với chi nhánh được phân công |
| FR-14 | Bắt đầu tạo đơn ở chi nhánh được giao | Employee chỉ tạo đơn trong chi nhánh đang được cấp quyền |
| FR-15 | Chọn size và nhận giá tương ứng | Không thêm món khi chưa chọn size; đổi size làm giá thay đổi đúng |
| FR-17 | Chỉnh giỏ trước khi xác nhận | Thêm/sửa/xóa món cập nhật tổng tiền; chưa có bản ghi đơn trước khi xác nhận cuối |
| FR-18 | Xác nhận và lưu đơn | Đơn có mã, chi nhánh, người tạo, chi tiết, tổng tiền chính xác; trạng thái ban đầu Thành công; lỗi lưu không để lại đơn dở dang |
| FR-22 | Nhập kho thủ công có phân quyền | Người có quyền nhập số lượng hợp lệ; tồn tăng đúng; giao dịch lưu đúng chi nhánh và người thực hiện |
| FR-23 | Xuất kho thủ công, chặn tồn âm | Xuất hợp lệ làm giảm tồn đúng; số lượng vượt tồn bị từ chối; không phát sinh tồn âm |
| FR-27 | Owner xem doanh thu theo chi nhánh | Bộ lọc chi nhánh chỉ tổng hợp đơn Thành công của chi nhánh đó |
| FR-28 | Admin Chi nhánh xem doanh thu trong phạm vi | Chỉ xem chi nhánh được giao; số liệu chỉ gồm đơn Thành công |
| FR-33 | Admin Tổng quản lý Admin Chi nhánh và phân công | Tạo/kích hoạt/vô hiệu hóa tài khoản và cấp/thu hồi phạm vi; quyền truy cập thay đổi theo phân công hiện hành |

### 4.2. Yêu cầu được làm rõ theo MVP

| Mã | Nội dung cần làm rõ | Tiêu chí chấp nhận theo phạm vi hiện hành |
|---|---|---|
| FR-06 | Cập nhật hồ sơ chi nhánh — ưu tiên gốc “Nên có” | Chỉ sửa thuộc tính MVP cho phép ở chi nhánh được giao; cần xác nhận danh sách trường trước khi viết test case chi tiết |
| FR-07 | Quản lý Employee | Admin Chi nhánh chỉ quản lý Employee trong phạm vi; tài khoản vô hiệu hóa không đăng nhập; một Employee không có hai phân công đang hiệu lực |
| FR-16 | Topping, ghi chú và số lượng | Lưu số lượng nguyên dương, topping hợp lệ và ghi chú; tối đa ba phần mỗi topping; bỏ trống trường tùy chọn không làm hỏng đơn |
| FR-19 | Employee xem đơn và gửi báo sai | Chỉ xem đơn do mình tạo; chỉ báo sai đơn đã hoàn tất thuộc chi nhánh còn được phân công; một đơn chỉ có một báo cáo đang chờ; gửi báo sai không đổi trạng thái đơn/doanh thu |
| FR-20 | Admin Chi nhánh xem/sửa/hủy đơn | Chỉ thao tác trong phạm vi; sửa/hủy phải nhập lý do và có lịch sử; đơn đã hủy không mở lại |
| FR-21 | Quản lý danh mục kho theo chi nhánh | Danh mục kho được quản lý đúng phạm vi; nhập/xuất dùng đúng danh mục và chi nhánh |
| FR-25 | Xem tồn kho theo vai trò | Owner/Admin Tổng xem toàn hệ thống ở chế độ chỉ đọc; Admin Chi nhánh/Employee chỉ xem chi nhánh được giao và theo quyền kho; tồn không âm |
| FR-26 | Dashboard doanh thu toàn hệ thống cho Owner | Chỉ tổng hợp đơn Thành công; đơn Đã hủy bị loại trừ. Việc gửi báo sai không đổi doanh thu; sau khi Admin sửa/hủy, số liệu phản ánh dữ liệu đã xử lý |
| FR-34 | Báo sai đơn với lý do | Lý do được lưu cùng đơn/báo cáo; không đổi trạng thái đơn hoặc doanh thu; chỉ một báo cáo chờ cho mỗi đơn |
| FR-35 | Admin xử lý báo sai | Admin đúng phạm vi sửa số lượng hoặc hủy; lý do/lịch sử được lưu; sau xử lý, báo cáo rời hàng chờ và lý do gần nhất vẫn xem được |
| FR-38 | Quy tắc tổng hợp doanh thu | Chỉ tính đơn Thành công theo chi nhánh và ngày tạo đơn quy đổi giờ Việt Nam; loại đơn Đã hủy. Gửi báo sai không đổi trạng thái/doanh thu; sửa/hủy sau xử lý cập nhật số liệu theo dữ liệu đơn cuối cùng |

### 4.3. Yêu cầu hoãn khỏi MVP

| Mã | Nội dung gốc | Cách xử lý |
|---|---|---|
| FR-24 | Employee kiểm kê thực tế và lập phiếu | Không đưa vào tiêu chí nghiệm thu MVP; ghi backlog/ngoài phạm vi |
| FR-29–FR-32 | Nhập, sửa, xem và bảo vệ dữ liệu bảng lương | Hoãn; không kiểm thử bảng lương trong MVP |
| FR-36 | Điều chuyển Employee giữa chi nhánh | Hoãn; chỉ kiểm tra tính nhất quán phân công đang hiệu lực trong các luồng hiện hành nếu có |
| FR-37 | Admin phê duyệt/từ chối kiểm kê | Hoãn cùng chức năng kiểm kê |
| FR-39 | Tính thực lĩnh | Hoãn cùng bảng lương |

## 5. Yêu cầu phi chức năng và phương pháp đo

Requirement List v1.0 xác định NFR-01, NFR-02, NFR-04, NFR-05, NFR-08 là **Bắt buộc**; NFR-03, NFR-06, NFR-07 là **Nên có**. Hiện chưa có kết quả thực nghiệm nào được ghi tại đây.

| Mã / ưu tiên | Tiêu chí đo/kiểm tra | Phương pháp và bằng chứng |
|---|---|---|
| NFR-01 — Bắt buộc: bảo mật mật khẩu | Không lưu hoặc trả mật khẩu dạng rõ; thông tin sai không xác thực | Kiểm tra CSDL thử và response đã khử bí mật; lưu kết quả, không lưu mật khẩu/token trong báo cáo |
| NFR-02 — Bắt buộc: phân quyền server | Thao tác trái vai trò/ngoài chi nhánh bị từ chối; không rò dữ liệu | Thử bốn vai trò qua giao diện và URL/API trực tiếp; ghi vai trò, chi nhánh, request đã khử bí mật, phản hồi và kết quả |
| NFR-03 — Nên có: hiệu năng | Với dữ liệu demo, 95% thao tác danh sách/dashboard cơ bản ≤3 giây khi 10 người dùng đồng thời | Nếu môi trường cho phép, chạy tải với cấu hình máy, dữ liệu, số người dùng và thời lượng xác định; lưu log/summary. Đây là mục tiêu, chưa phải kết quả; kiểm tải mở rộng đang ngoài phạm vi cam kết |
| NFR-04 — Bắt buộc: responsive | Luồng chính sử dụng được ở viewport 360px, 768px và 1366px; không tràn ngang ngoài bảng có chủ đích | Chụp ảnh và checklist theo màn hình, trình duyệt, viewport; kiểm tra nút, nội dung và thao tác |
| NFR-05 — Bắt buộc: ổn định/giao dịch | Lỗi/xung đột không tạo dữ liệu thiếu, trùng hoặc lệch tồn; thông báo lỗi rõ | Giả lập lỗi/xung đột khi tạo/sửa/hủy đơn và nhập/xuất kho; đối chiếu trước/sau. Phê duyệt kiểm kê bị hoãn |
| NFR-06 — Nên có: khả năng sử dụng | Ba người kiểm thử nội bộ có thể tạo đơn một món trong ≤2 phút sau hướng dẫn ngắn | Ghi thời gian thực, số người tham gia, hướng dẫn, kết quả và khó khăn; không điền số liệu khi chưa thử |
| NFR-07 — Nên có: tương thích trình duyệt | Đăng nhập, menu, tạo đơn và dashboard hoạt động trên Chrome/Edge hiện hành và Chrome Android | Ghi phiên bản trình duyệt, thiết bị, hệ điều hành, build và kết quả từng luồng |
| NFR-08 — Bắt buộc: toàn vẹn dữ liệu | Quan hệ dữ liệu hợp lệ; không tồn âm; không có hai phân công chi nhánh hiệu lực cho một Employee | Kiểm tra ràng buộc CSDL và ca biên; lưu bằng chứng đã khử dữ liệu nhạy cảm. Payroll và transfer workflow đang hoãn |

## 6. Truy vết và quy ước kiểm chứng

Mỗi test case ở T05/T07 phải liên kết với mã FR/NFR, vai trò/chi nhánh, tiền điều kiện, dữ liệu, commit SHA, schema/seed, môi trường, bước chạy, kết quả mong đợi/thực tế và bằng chứng.

Quy ước trạng thái:
- **Pass:** đã chạy đủ tiêu chí trên build/môi trường ghi rõ và có bằng chứng.
- **Fail:** thực tế khác tiêu chí; mở Bug Report có bước tái hiện, ảnh hưởng, mức độ và bằng chứng.
- **Blocked:** không chạy được vì thiếu build, endpoint, tài khoản, dữ liệu, môi trường hoặc quyền; ghi điều kiện còn thiếu và người cung cấp.
- **Not Run:** chưa thực hiện; không tự đổi thành Pass hoặc Blocked.

Bài tập kho trước đây có một bài kiểm thử tích hợp tổng hợp Pass gồm nhiều thao tác bên trong; phải đếm là **một test case tích hợp**, không tách thành nhiều Pass. Chỉ tái sử dụng khi xác nhận đúng commit, DB, fixture và môi trường; không đại diện toàn hệ thống. Kết quả build/static analysis cũng chỉ áp dụng cho project, cấu hình và commit đã chạy.

## 7. Điểm cần xác nhận trước khi chốt baseline

| Mã | Điểm cần xác nhận | Nguồn/người cần xác nhận | Ảnh hưởng |
|---|---|---|---|
| Q-01 | Phạm vi MVP đến 26/11 có phải baseline cuối cùng cho đồ án SQA/QC không; được PCG/giảng viên phê duyệt hay mới là quyết định nội bộ? | Nhóm trưởng/PCG theo thẩm quyền | Không tuyên bố đã được phê duyệt bên ngoài |
| Q-02 | Danh sách trường FR-06 mà Admin Chi nhánh được sửa | Nhóm trưởng/BA | Chưa viết test case chi tiết cho các trường dữ liệu |
| Q-03 | Candidate commit, bản deploy, schema và fixture nào sẽ được kiểm thử | Người bàn giao T06/T07 và nhóm trưởng | Chưa thể kết luận runtime đạt |
| Q-04 | Môi trường có đủ điều kiện chạy NFR-03 với 10 người dùng đồng thời không | Người phụ trách môi trường | Nếu không có, ghi Blocked/Not Run; không nới ngưỡng |
| Q-05 | Lịch và người tham gia đo NFR-06 (3 người, ≤2 phút) | Nhóm trưởng/người điều phối | Chưa có kết quả usability |
| Q-06 | Phiên bản Chrome/Edge/Android dùng trong lượt kiểm thử | Người thực hiện T07 | Bằng chứng tương thích phải ghi đúng thiết bị/phiên bản |
| Q-07 | Product Backlog/RTM cũ có cần cập nhật mapping theo 20 FR giữ lại, 11 FR làm rõ, 8 FR hoãn không | Người quản lý backlog/nhóm trưởng | Không dùng WBS/mapping cũ để suy ra phạm vi mới |

## 8. Điều kiện hoàn tất T02

T02 chỉ nên chuyển sang **Chờ duyệt** khi:
1. Nhóm trưởng xác nhận phân loại phạm vi MVP; Q-01/Q-02 có quyết định hoặc được ghi rõ là chưa xác nhận.
2. Mỗi FR/NFR thuộc phạm vi có mã, nguồn, vai trò, tiêu chí chấp nhận và phương pháp kiểm chứng.
3. Yêu cầu hoãn được đánh dấu rõ, không gộp vào số liệu nghiệm thu MVP.
4. Markdown được commit/push trên nhánh cá nhân; DOCX được lưu tại thư mục Drive T02.
5. Jira KAN-2 có liên kết sản phẩm và các điểm cần review.

Hoàn tất tài liệu không đồng nghĩa phần mềm đã đạt yêu cầu. Chỉ ghi nhận kết quả kiểm thử sau khi T07 cung cấp bằng chứng thực tế theo build và môi trường cụ thể.

## 9. Nguồn tham chiếu

1. Requirement List v1.0.xlsx — Functional Requirements và Non-functional Requirements (tài liệu nội bộ nhóm).
2. BranchFlow, docs/mvp-scope.md, phạm vi MVP đến 26/11/2026: https://github.com/TN13007/BranchFlow/blob/main/docs/mvp-scope.md
3. BranchFlow_NguCanhChung.md — cập nhật đối chiếu 18/11/2026 (tài liệu nội bộ).
4. BranchFlow_ProductBacklog_RTM_Tuan2.xlsx và BranchFlow_BaoCao_Tuan3.pdf (truy vết/thiết kế lịch sử, không phải bằng chứng nghiệm thu).
5. Kế hoạch SQA của bài tập học phần (đầu vào để kế thừa hoạt động QA/QC; cần đối chiếu bản đã được nhóm trưởng xác nhận).
6. Jira KAN-2 — T02: https://qaqcg7.atlassian.net/browse/KAN-2

---

**Người lập:** Nguyễn Phước Thuần  
**Người rà soát:** Chờ phân công/xác nhận  
**Quyết định baseline:** Chưa xác nhận  
**Ngày xác nhận:** Chưa xác nhận
