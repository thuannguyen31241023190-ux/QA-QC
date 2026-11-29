# CHƯƠNG 4: KIỂM SOÁT CHẤT LƯỢNG VÀ QUẢN LÝ LỖI (DỰ THẢO T10)

> **Thông tin trạng thái tài liệu (T10 — KAN-11):**
> - **Người phụ trách:** Nguyễn Công Thành (Nhóm 7 — SQA/QC UEH).
> - **Phiên bản:** Dự thảo `v0.1` ngày `29/11/2026` (hạn nội bộ: `04/12/2026`).
> - **Trạng thái phụ thuộc:** Được biên soạn từ dữ liệu thực tế của `T05` (47 ca kiểm thử), `T07` (đợt chạy local ngày `29/11/2026`, commit `a7f0115`), bản nháp `T08` và `T13` của Bá Thành Chí Khang (ngày `22/11` & đối chiếu `29/11`). **Còn chờ đồng bộ bản chốt cuối của `T08`, `T09` (Nguyễn Phước Thuần), `T13` (sau khi nhập CSV `T07`) và lượt kiểm thử UI bổ sung** trước khi ghép vào báo cáo tổng hợp `T12`.

---

## 4.1. Tổ chức thực thi kiểm thử và kiểm soát chất lượng

Hoạt động kiểm soát chất lượng (Quality Control — QC) cho hệ thống BranchFlow được tổ chức theo nguyên tắc truy vết hai chiều từ phạm vi MVP đã xác nhận tại `T01` (`P01–P08`) và danh mục yêu cầu chất lượng tại `T02` (`31` yêu cầu chức năng giữ lại/làm rõ trong MVP và `8` yêu cầu phi chức năng `NFR-01`–`NFR-08`). Các chức năng đã hoãn gồm bảng lương (`FR-29`–`FR-32`, `FR-39`), điều chuyển nhân viên (`FR-36`), kiểm kê và duyệt phiếu kho (`FR-24`, `FR-37`), báo sai nhiều bước, dashboard nâng cao và kiểm tải mở rộng được tách riêng ra khỏi mẫu số kiểm thử MVP.

Để bảo đảm tính trung thực và khả năng kiểm chứng lại, dữ liệu thực thi kiểm thử của nhóm được phân tách rõ theo **môi trường**, **phiên bản mã nguồn** và **phương pháp kiểm tra**, không cộng gộp số liệu giữa các lớp khác nhau:

| Nguồn kiểm thử | Phiên bản / Môi trường | Phạm vi & Phương pháp | Mẫu số & Vai trò trong báo cáo |
|---|---|---|---|
| **Đợt chạy chính T07 (`RUN-T07-LOCAL-20261129` & `TRX`)** | Commit `a7f0115b` (nhánh `main`), Windows 11, `.NET 10` Release, `BranchFlow.Api` cục bộ + SQL Server `BranchFlow_Test` | Thực thi 39/47 ca theo danh mục T05 (38 ca HTTP/API + đối chiếu SQL trực tiếp cho 4 vai trò; 1 ca tích hợp kho `TC-STK-01`) | Nguồn số liệu chính thức của bộ Test Case T05/T07 (`39 Pass / 0 Fail / 4 Blocked / 4 Not Run`) |
| **Bộ kiểm thử tự động đi kèm (`t07-dotnet-test.trx`)** | Commit `a7f0115b`, `.NET 10` Release + `BranchFlow_Test` | Chạy toàn bộ dự án `BranchFlow.Tests` (Unit + SQL Integration) | `128` bài tự động (`126 Passed / 2 Failed`); dùng làm bằng chứng bổ trợ và phát hiện lỗi hạ tầng `BUG-T07-01`, không cộng vào mẫu số 47 TC |
| **Lượt kiểm tra kỹ thuật Azure của Khang (T06/T08/T13 — 22/11/2026)** | Môi trường Azure public (`branchflow-team-web-khang153.azurewebsites.net`), SHA binary chưa xác nhận trực tiếp | 96 phép kiểm HTTP/API (`KH-001`–`KH-096`) + 12 phép kiểm form Web HTTP | `108` phép kiểm kỹ thuật độc lập (`95/96` đạt lần đầu, `KH-085` gián đoạn phản hồi, retest `RT-002` đạt `409`; kết quả hiệu lực `108/108`); giữ tách riêng với đợt chạy local T07 |

Mọi minh chứng đầu ra (JSON, CSV, TRX, log văn bản) đều được kiểm soát bảo mật: không lưu mật khẩu tài khoản thử, khóa ký JWT hoặc chuỗi kết nối chứa thông tin nhạy cảm; các dữ liệu thử nghiệp vụ trên CSDL đều gắn tiền tố `SQA-CT-20261129` (đợt T07) hoặc `SQA-KH-20261122` (đợt Khang) và được hủy/khôi phục trạng thái tồn kho sau lượt thử.

---

## 4.2. Thiết kế bộ Test Case và kết quả thực thi kiểm thử

### 4.2.1. Cấu trúc bộ 47 Test Case (T05)
Từ cơ sở 31 yêu cầu chức năng trong phạm vi MVP và 8 yêu cầu phi chức năng tại `T02`, nhóm thiết kế **47 ca kiểm thử có mã duy nhất** (vượt mức tối thiểu 30 ca theo yêu cầu học phần), bao phủ cả 4 loại tình huống: luồng thành công (Positive), sai dữ liệu đầu vào (Negative), giá trị biên (Boundary — như giới hạn 3 phần topping/ly, xuất kho về đúng 0, số lượng ly tối đa 999) và kiểm soát truy cập trái quyền (Security — 4 vai trò và cô lập chéo chi nhánh). Từng ca kiểm thử đều được truy vết đến mã `P01–P08` và `FR/NFR` trong Ma trận truy vết (Phụ lục `T05`).

### 4.2.2. Kết quả thực thi đợt T07 (Ngày 29/11/2026 — Local `a7f0115`)

| Nhóm phạm vi (T01) | Tổng ca | Pass | Fail | Blocked | Not Run | Tỷ lệ thực thi |
|---|---:|---:|---:|---:|---:|---:|
| P01 — Đăng nhập & phiên (`FR-01`, `04`, `07`, `NFR-01`) | 5 | 5 | 0 | 0 | 0 | 100% |
| P02 — Phân quyền & chi nhánh (`FR-02`, `03`, `05`, `08`, `14`, `NFR-02`) | 6 | 6 | 0 | 0 | 0 | 100% |
| P03 — Menu, size & topping (`FR-09`–`13`) | 5 | 5 | 0 | 0 | 0 | 100% |
| P04 — Tạo đơn & tra cứu đơn (`FR-12`, `14`–`19`, `23`, `NFR-02`, `05`) | 10 | 8 | 0 | 0 | 2 | 80,0% |
| P05 — Báo sai, sửa & hủy đơn (`FR-19`, `20`, `34`, `35`, `38`, `NFR-02`) | 5 | 5 | 0 | 0 | 0 | 100% |
| P06 — Nhập/xuất kho thủ công (`FR-21`–`23`, `25`, `NFR-02`, `05`, `08`) | 5 | 5 | 0 | 0 | 0 | 100% |
| P07 — Doanh thu (`FR-26`–`28`, `38`, `NFR-02`) | 4 | 3 | 0 | 0 | 1 | 75,0% |
| P08 — Chi nhánh & nhân viên (`FR-06`, `07`, `33`, `NFR-08`) | 3 | 2 | 0 | 1 | 0 | 66,7% |
| NFR — Responsive, tương thích, sử dụng, hiệu năng (`NFR-03`, `04`, `06`, `07`) | 4 | 0 | 0 | 3 | 1 | 0,0% |
| **Tổng cộng phạm vi MVP** | **47** | **39** | **0** | **4** | **4** | **82,98%** |

**Phân tích kết quả thực thi:**
- **Tỷ lệ thực thi đạt `82,98%` (`39/47` ca)** và **tỷ lệ đạt trên bộ đã chạy đạt `100%` (`39/39` ca)**. Toàn bộ các nhóm nghiệp vụ lõi phía máy chủ và cơ sở dữ liệu (`P01`, `P02`, `P03`, `P05`, `P06`) đều đạt `100%` số ca thiết kế.
- Các quy tắc bảo mật và toàn vẹn dữ liệu trọng yếu đã được xác minh trực tiếp bằng HTTP/SQL: mật khẩu được băm trong `dbo.AppUser` và không trả ra JSON (`TC-AUTH-05`); Owner bị chặn `403` ở mọi API ghi (`TC-RBAC-01`); Employee và Admin Chi nhánh bị chặn `403` khi truy cập chéo chi nhánh `BF-DEMO-02` (`TC-RBAC-02`, `TC-RBAC-03`, `TC-ADJ-05`, `TC-STK-04`, `TC-REV-02`); client tự chèn trường `unitPrice`/`totalAmount` vào JSON tạo đơn bị từ chối `400` (`TC-ORD-05`); vòng đời doanh thu đối chiếu chính xác qua đủ 4 bước tạo (`+51.000đ`) -> báo sai (không đổi `51.000đ`) -> sửa 2 ly (`102.000đ`) -> hủy (quay về `0đ`, `TC-REV-03`); bán hàng không tự trừ tồn kho (`TC-ORD-10`); xuất kho chặn số lượng `<= 0` hoặc vượt tồn, cho phép xuất đúng về `0` và chặn xuất tiếp (`TC-STK-03`, `TC-STK-05`).
- Tuân thủ nghiêm quy ước tại `T02`, bài kiểm thử tích hợp kho (`StockTransactionIntegrationTests` trong `t07-dotnet-test.trx`) chỉ được tính là **1 ca tích hợp (`TC-STK-01`)**, không tách thành 5 ca Pass riêng.
- **8 ca chưa hoàn tất** được phân loại minh bạch thành **4 ca `Blocked`** (`TC-ORG-03` chờ chốt danh sách trường `FR-06` theo `Q-02`, `TC-NFR-02` chờ thiết bị Android thật/phiên bản `Q-06`, `TC-NFR-03` chờ tổ chức 3 người thử Usability `Q-05`, `TC-NFR-04` chờ xác nhận môi trường tải 10 CCU `Q-04`) và **4 ca `Not Run`** (`TC-ORD-01`, `TC-ORD-09`, `TC-REV-04`, `TC-NFR-01` — cần lượt kiểm thử tương tác giao diện trình duyệt thật trên commit `a7f0115`).

---

## 4.3. Quy trình quản lý lỗi và quy ước phân loại

Quy trình kiểm soát và theo dõi lỗi của Nhóm 7 (thống nhất với `T08`) áp dụng vòng đời 6 trạng thái nhằm bảo đảm mọi sai lệch đều được kiểm tra trùng lặp, truy vết và xác minh lại trước khi đóng:

| Trạng thái lỗi | Điều kiện chuyển trạng thái | Trách nhiệm chính |
|---|---|---|
| **Mới (New)** | Có mã lỗi duy nhất, môi trường, commit/release, bước tái hiện, kỳ vọng, thực tế và minh chứng đính kèm. | Người kiểm thử (Thành / Khang) |
| **Đã xác nhận (Confirmed)** | Nhóm tái hiện được và xác nhận sai lệch so với yêu cầu đã chốt (`T01`/`T02`). | Nhóm trưởng / QC |
| **Đang xử lý (In Progress)** | Đã chỉ định người xử lý và phương án sửa đổi. | Người phụ trách sửa |
| **Chờ kiểm thử lại (Ready for Retest)** | Có bản sửa kèm commit SHA hoặc release ID cụ thể. | Người phụ trách sửa |
| **Đóng (Closed)** | Kiểm thử lại (Retest) đạt và kiểm thử hồi quy không làm hỏng luồng liên quan, có xác nhận review. | QC & Nhóm trưởng |
| **Mở lại (Reopened)** | Bản sửa chưa khắc phục triệt để hoặc gây lỗi hồi quy. | QC |

**Quy ước phân loại Mức độ nghiêm trọng (Severity) và Mức độ ưu tiên (Priority):**
- **Critical (Nghiêm trọng):** Chặn luồng nghiệp vụ cốt lõi (không thể đăng nhập, không thể tạo đơn), vi phạm bảo mật/phân quyền chéo chi nhánh hoặc gây sai lệch/mất toàn vẹn dữ liệu nghiêm trọng (tồn kho âm, sai tổng doanh thu).
- **Major (Lớn):** Một chức năng quan trọng sai kỳ vọng nhưng còn cách xử lý thay thế; lỗi kiểm thử tích hợp/phản hồi không ổn định ảnh hưởng trải nghiệm.
- **Minor (Nhỏ):** Sai lệch cục bộ về hiển thị, câu chữ thông báo, hoặc lỗi hạ tầng kịch bản kiểm thử tự động không ảnh hưởng vận hành người dùng cuối.
- **Priority (`P1` / `P2` / `P3`):** Xác định thứ tự xử lý theo rủi ro nghiệp vụ và nguồn lực, tách biệt độc lập với mức độ nghiêm trọng.

---

## 4.4. Tổng hợp danh mục lỗi, sự cố môi trường và quan sát cần xác minh

Để tránh làm sai lệch bức tranh chất lượng sản phẩm, nhóm tách bạch rõ **4 nhóm bản ghi** trong quá trình kiểm soát lỗi (không gộp sự cố hạ tầng hoặc quan sát đọc mã chưa xác minh vào số lỗi nghiệp vụ):

| Phân loại bản ghi | Mã bản ghi | Tóm tắt thực tế & Bằng chứng | Trạng thái hiện hành |
|---|---|---|---|
| **Lỗi nghiệp vụ sản phẩm xác nhận** | *(Chưa phát sinh)* | **0 lỗi** trong 39 ca T07 local và 108 phép kiểm Azure (ngày 22/11). *Lưu ý: con số 0 chỉ phản ánh phạm vi đã kiểm tra, không đồng nghĩa hệ thống không còn lỗi ở phần UI/chưa chạy.* | Theo dõi tiếp khi chạy 4 ca UI `Not Run` |
| **Lỗi hạ tầng kiểm thử tự động (Mới — T07)** | **`BUG-T07-01`** | Chạy `dotnet test BranchFlow.slnx -c Release` trên `a7f0115` + `BranchFlow_Test` cho `126 Passed / 2 Failed` (`AuthRepositoryAccessIntegrationTests` & `RevenueServiceIntegrationTests`). Nguyên nhân xác minh: test cứng hóa `FixedTimeProvider(2026-11-07)` nhỏ hơn `EffectiveFrom = 2026-11-10` của dữ liệu seed trong `BranchFlow_Test`. Bằng chứng: `t07-dotnet-test.trx`. | **Mới** — chuyển `T08`; **chưa có bản sửa và chưa retest** |
| **Sự cố truy cập môi trường (T08 — 22/11)** | **`KH-ENV-01`** | Trên Azure public ngày `22/11/2026`, lượt đăng nhập đầu bị timeout 45s và phép kiểm `KH-085` (`POST /api/orders/369/report` trên đơn đã hủy) không nhận mã HTTP (~18,6s), không ghi nhận 5xx. Retest `RT-002` trả `409` đúng kỳ vọng. | **Không còn tái hiện ở lần retest**, nguyên nhân hạ tầng chưa xác minh |
| **Cơ chế giới hạn truy cập (Không phải lỗi)** | *Rate limit 429* | Chính sách `auth-login` (`Program.cs:74–85`) giới hạn `5 lần đăng nhập/phút/IP`, trả `429` khi gọi lặp nhanh trong chuẩn bị/test. | Ghi nhận hành vi theo thiết kế |
| **Quan sát đọc mã Walkthrough (Chưa phải lỗi)** | **`QS-01`–`QS-09`** | 9 nhận định độc lập chuẩn bị cho phiên Walkthrough luồng tạo đơn (`17/12/2026`), nổi bật như `QS-05` (`MaxSelections` khóa cứng 1 lựa chọn/nhóm) và `QS-09` (câu hỏi idempotency khi đứt mạng sau commit). | **Chờ phiên Walkthrough** — không đưa vào biểu đồ lỗi sản phẩm |

---

## 4.5. Hoạt động kiểm thử lại (Retest), kiểm thử hồi quy và liên kết bằng chứng

1. **Nguyên tắc bảo toàn lịch sử kiểm thử lại:** Khi một ca kiểm thử hoặc phép kiểm gặp sự cố cần chạy lại (như `KH-085` -> `RT-002` trên Azure ở `T08`/`T13`), bản ghi lỗi/gián đoạn lần đầu vẫn được lưu nguyên vẹn trong nhật ký gốc (`results.json`), còn bảng kết quả hiệu lực (`effective-results.csv`) liên kết tới mã lần chạy lại để xác định trạng thái cuối cùng. Không xóa lịch sử lỗi cũ để làm đẹp tỷ lệ đạt.
2. **Xác minh đối với `BUG-T07-01`:** Vì đến thời điểm lập dự thảo Chương 4 (`29/11/2026`) chưa có bản sửa mã test và chưa chạy lại `dotnet test`, tài liệu **không công bố `BUG-T07-01` đã khắc phục**; lỗi này được giữ nguyên trạng thái `Mới` cho tới khi có commit sửa mốc thời gian fixture và tệp `.trx` chạy lại đạt `128/128`.
3. **Liên kết bảng, hình và phụ lục (dự kiến ghép vào `T12`):**
   - *Phụ lục A (`T05`):* Bộ 47 Test Case và Ma trận truy vết Yêu cầu – Phạm vi – Test Case (`T05_BoTestCase_RTM_NguyenCongThanh.docx`, `T05_TestCases_BranchFlow.csv`).
   - *Phụ lục B (`T07`):* Nhật ký thực thi 47 ca kiểm thử (`T07_KetQuaKiemThu_47TC.csv`), log HTTP/SQL (`T07-ApiSql-Execution-2026-11-29.json`) và kết quả kiểm thử tự động (`t07-dotnet-test.trx`).
   - *Phụ lục C (`T08` & `T13`):* Sổ đăng ký lỗi/sự cố (`bug-and-incident-register.csv`) và ảnh chụp Dashboard kết quả kiểm thử (`BranchFlow_Dashboard_Khang.html` sau khi đồng bộ dữ liệu T07).

---

## 4.6. Giới hạn hiện tại và đầu mục cần cập nhật trước bản nộp cuối

*(Ghi chú phục vụ rà soát nhóm trước mốc `04/12/2026` — cần xóa ghi chú nội bộ này sau khi cập nhật đủ số liệu chốt):*
1. **Chờ hoàn thiện 4 ca UI `Not Run`** (`TC-ORD-01`, `TC-ORD-09`, `TC-REV-04`, `TC-NFR-01`) trên trình duyệt thật ở commit `a7f0115` để bổ sung hình ảnh minh chứng giao diện vào Mục 4.2.
2. **Chờ nhóm chốt các điểm mở `Q-02`, `Q-04`, `Q-05`, `Q-06`** để quyết định giữ nguyên `4 Blocked` với giải trình giới hạn hay tổ chức chạy bổ sung (như đo Usability 3 người cho `TC-NFR-03`).
3. **Chờ Khang cập nhật `T08` và `T13` sau khi nhận `T07_KetQuaKiemThu_47TC.csv`**, cùng bản đánh giá `T09` của Thuần để đồng bộ nhất quán 100% số liệu, bảng và hình chụp Dashboard giữa Chương 3, Chương 4 và Chương 5.
