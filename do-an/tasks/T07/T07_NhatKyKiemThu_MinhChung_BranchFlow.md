# T07 — Nhật ký thực hiện kiểm thử và bộ minh chứng — BranchFlow

## 1. Thông tin đợt thực thi kiểm thử

- **Học phần:** Đảm bảo và Kiểm soát Chất lượng Phần mềm (SQA/QC) — UEH, Nhóm 7.
- **Công việc:** T07 (`KAN-6`) — Thực hiện kiểm thử và ghi minh chứng.
- **Người thực hiện:** Nguyễn Công Thành (nhánh cá nhân: `nguyen-cong-thanh`).
- **Thời điểm thực thi:** 29/11/2026 (22:09–22:20 giờ Việt Nam).
- **Mã nguồn đối chiếu:** BranchFlow nhánh `main`, commit SHA `a7f0115b3fd8ac862bf6bceaa0c6ee6f420d6e76` (khớp SHA nguồn được đối chiếu tại T06).
- **Môi trường thực thi:** Máy cục bộ Windows 11, `.NET 10` (`Release`, `0 Warning(s), 0 Error(s)`), `BranchFlow.Api` chạy cục bộ ở chế độ `Production` tại `http://127.0.0.1:17507`, kết nối SQL Server local CSDL thử `BranchFlow_Test` (không tác động `BranchFlow_Dev` hay Azure demo dùng chung).
- **Mã lượt chạy (`RunId`):**
  - `RUN-T07-TRX-20261129`: Bộ kiểm thử tự động `dotnet test BranchFlow.slnx -c Release` kèm tích hợp SQL `BranchFlow_Test` (`t07-dotnet-test.trx`).
  - `RUN-T07-LOCAL-20261129`: Lượt kiểm thử trực tiếp 38 ca HTTP/API + đối chiếu SQL trên 4 vai trò (`demo.owner`, `demo.systemadmin`, `demo.branchadmin.01/02`, `demo.employee.a/b/locked`) theo danh mục 47 ca T05.
- **Trạng thái bàn giao:** Đã hoàn tất thực thi **39/47 ca kiểm thử** (`82,98%`) trên môi trường local có bằng chứng thật; còn **4 ca `Blocked`** (phụ thuộc điều kiện/xác nhận của nhóm `Q-02`, `Q-04`, `Q-05`, `Q-06`) và **4 ca `Not Run`** (cần lượt kiểm thử tương tác giao diện trình duyệt thật trên `a7f0115`). **Chưa tuyên bố kiểm thử toàn bộ UI hay nghiệm thu bản Azure public.**

---

## 2. Tổng hợp kết quả theo 47 Test Case (T05)

### 2.1. Chỉ số tổng quan đợt chạy T07 (Local — commit `a7f0115`)

| Chỉ số | Giá trị | Ghi chú và quy ước mẫu số |
|---|---:|---|
| Tổng số Test Case trong phạm vi MVP (T05) | **47** | Phủ P01–P08 (31 FR MVP + 8 NFR); không gồm 8 FR đã hoãn |
| Số ca **Pass** | **39** | 38 ca API + SQL trực tiếp (`RUN-T07-LOCAL-20261129`) + 1 ca tích hợp kho `TC-STK-01` (`RUN-T07-TRX-20261129`) |
| Số ca **Fail** | **0** | Không phát hiện lỗi nghiệp vụ trong 39 ca đã thực thi (ghi nhận riêng 1 lỗi hạ tầng test `BUG-T07-01`) |
| Số ca **Blocked** | **4** | `TC-ORG-03` (chờ Q-02), `TC-NFR-02` (Q-06), `TC-NFR-03` (Q-05), `TC-NFR-04` (Q-04) |
| Số ca **Not Run** | **4** | `TC-ORD-01`, `TC-ORD-09`, `TC-REV-04`, `TC-NFR-01` (cần lượt kiểm thử tương tác UI trình duyệt trên `a7f0115`) |
| Tỷ lệ thực thi (`(Pass + Fail) / 47`) | **82,98%** | 39 / 47 ca trong phạm vi MVP |
| Tỷ lệ đạt trên bộ đã thực thi (`Pass / (Pass + Fail)`) | **100%** | 39 / 39 ca đã chạy (không đưa `Blocked` / `Not Run` vào mẫu số đạt) |

> **Quy tắc tách bạch nguồn số liệu (theo T02, T08 và T13):**
> - Không cộng gộp bộ `128` kiểm thử tự động (`t07-dotnet-test.trx`: `126 Passed / 2 Failed`) hay `108` phép kiểm Azure ngày `22/11` của Khang vào mẫu số `47` Test Case của T05/T07.
> - Bài kiểm thử tích hợp kho (`StockTransactionIntegrationTests`) được tính đúng **1 ca tích hợp (`TC-STK-01`)**, không tách thành 5 ca Pass riêng.
> - Kết quả trên là kết quả **local `BranchFlow_Test`** tại commit `a7f0115`, không tự suy rộng thành kết quả bản deploy Azure public khi chưa xác nhận SHA binary Azure.

### 2.2. Phân bố kết quả theo 9 nhóm kiểm thử

| Nhóm phạm vi | Tổng ca | Pass | Fail | Blocked | Not Run |
|---|---:|---:|---:|---:|---:|
| P01 — Đăng nhập & phiên | 5 | 5 | 0 | 0 | 0 |
| P02 — Phân quyền & chi nhánh | 6 | 6 | 0 | 0 | 0 |
| P03 — Menu, size & topping | 5 | 5 | 0 | 0 | 0 |
| P04 — Tạo đơn & tra cứu đơn | 10 | 8 | 0 | 0 | 2 |
| P05 — Báo sai, sửa & hủy đơn | 5 | 5 | 0 | 0 | 0 |
| P06 — Nhập/xuất kho thủ công | 5 | 5 | 0 | 0 | 0 |
| P07 — Doanh thu | 4 | 3 | 0 | 0 | 1 |
| P08 — Chi nhánh & nhân viên | 3 | 2 | 0 | 1 | 0 |
| NFR — Giao diện, tương thích, sử dụng, tải | 4 | 0 | 0 | 3 | 1 |
| **Tổng cộng** | **47** | **39** | **0** | **4** | **4** |

---

## 3. Kết quả kiểm thử tự động đi kèm (`t07-dotnet-test.trx`) và ghi nhận lỗi `BUG-T07-01`

### 3.1. Kết quả build và chạy `dotnet test BranchFlow.slnx -c Release`
- **Build Release (`T07-Build-Release.txt`):** Thành công, `0 Warning(s), 0 Error(s)` (15,85 giây).
- **Chạy kiểm thử tự động có SQL (`T07-DotnetTest-Summary.txt` & `t07-dotnet-test.trx`):**
  - Tổng: **128** bài kiểm thử tự động (`Unit` + `SQL Integration` trên `BranchFlow_Test`).
  - **Passed:** `126` (bao gồm `StockTransactionIntegrationTests` phục vụ `TC-STK-01`, `OrderTransactionIntegrationTests`, `RevenueIntegrationTests`, `CartTests`, `OrderPricingTests`, `OrderServiceTests`, `SessionTransportTests`).
  - **Failed:** `2` bài kiểm thử tích hợp SQL:
    1. `AuthRepositoryAccessIntegrationTests.GetAccessibleBranchesAsync_ReturnsBranchesAccordingToUserRoleAndAssignments`
    2. `RevenueServiceIntegrationTests.RevenueAsync_ReturnsOnlyBranchesAccessibleToCurrentUser`

### 3.2. Hồ sơ lỗi phát hiện mới chuyển giao sang T08 (`BUG-T07-01`)

| Trường thông tin | Nội dung xác minh |
|---|---|
| **Mã ghi nhận** | `BUG-T07-01` (Phân loại: **Lỗi hạ tầng kiểm thử tự động / Test Fixture Defect** — không phải lỗi nghiệp vụ ứng dụng) |
| **Mức độ / Ưu tiên đề xuất** | Minor / P3 (không ảnh hưởng vận hành người dùng cuối, nhưng làm đỏ pipeline kiểm thử tích hợp trên CSDL seed sau `07/11/2026`) |
| **Vị trí mã nguồn (`a7f0115`)** | `tests/BranchFlow.Tests/Integration/AuthRepositoryAccessIntegrationTests.cs:35–36` và `tests/BranchFlow.Tests/Integration/RevenueServiceIntegrationTests.cs` |
| **Điều kiện tái hiện** | Chạy `dotnet test BranchFlow.slnx -c Release` với `BRANCHFLOW_TEST_CONNECTION_STRING` trỏ vào `BranchFlow_Test` được seed vào ngày `10/11/2026` (`EffectiveFrom = 2026-11-10 02:54:01`). |
| **Thực tế quan sát** | Cả 2 bài kiểm thử cứng hóa `FixedTimeProvider(2026-11-07T10:00:00Z)` sớm hơn mốc `EffectiveFrom = 2026-11-10` trong `dbo.AdminBranchAssignment` và `dbo.EmployeeBranchAssignment`, khiến truy vấn phạm vi chi nhánh tại mốc `07/11` trả về rỗng (`Assert.Single() Failure: The collection was empty` và `Assert.NotEmpty() Failure`). |
| **Đối chiếu runtime thực tế** | Khi chạy API thực tế ở giờ hiện tại (`29/11/2026`), các ca phân quyền `TC-RBAC-01`–`06` và doanh thu `TC-REV-01`–`03` đều **Pass 100%**. |
| **Minh chứng** | `do-an/tasks/T07/evidence/t07-dotnet-test.trx` và `T07-DotnetTest-Summary.txt`. |
| **Trạng thái** | Mới (chuyển Bá Thành Chí Khang tổng hợp vào sổ `T08`; chưa có bản sửa và chưa kiểm thử lại). |

---

## 4. Tóm tắt kết quả thực tế 39 ca đạt (Pass)

*(Chi tiết từng mốc thời gian VN, mã yêu cầu, dữ liệu và mã HTTP đầy đủ nằm trong `T07_KetQuaKiemThu_47TC.csv` và `evidence/T07-ApiSql-Execution-2026-11-29.json`.)*

| Nhóm | Các ca đã Pass | Tóm tắt bằng chứng thực tế (đã khử mật khẩu/token) |
|---|---|---|
| **P01 (5/5)** | `TC-AUTH-01`–`05` | Đăng nhập 4 vai trò trả `200` đúng vai trò; sai mật khẩu/tài khoản trả `401`/`400`; `demo.employee.locked` (`IsActive=0`) trả `401`; đăng xuất `204` thu hồi refresh token (refresh lại trả `401`); SQL xác nhận `PasswordHash` đã băm (`>= 40` ký tự) và không trả trong JSON. Ghi nhận thêm chính sách `auth-login` rate limit `5 lần/phút/IP` trả `429` theo thiết kế `Program.cs:74–85`. |
| **P02 (6/6)** | `TC-RBAC-01`–`06` | Owner đọc 3 chi nhánh/nhân sự/doanh thu (`200`) và bị chặn `403` mọi API ghi; Employee A gọi menu/đơn/kho chi nhánh 2 trả `403`; BranchAdmin 01 chỉ thấy 1 chi nhánh (`id=1`), bị chặn `403` với chi nhánh 2 và tạo chi nhánh; 3 vai trò ngoài Employee gọi `POST /api/orders` trả `403`; 5 endpoint không token trả `401`; SystemAdmin thấy đủ 3 chi nhánh (`200`). |
| **P03 (5/5)** | `TC-MENU-01`–`05` | SystemAdmin tạo món thử `id=23` (`25.000đ`) và topping `id=11` (`6.000đ`) thành công (`200`); BranchAdmin 01 tắt món `23` tại B1 (`200`) làm B1=0 nhưng B2 vẫn=1; SystemAdmin ngừng bán toàn chuỗi làm B2=0; Employee A đọc menu B1 đúng (`200`); BranchAdmin tạo món/topping tổng bị chặn `403`. |
| **P04 (8/10)** | `TC-ORD-02`–`08`, `TC-ORD-10` | Tạo đơn hợp lệ `BF-DEMO-01-20261129-0001` (`id=1045`, `201`, `51.000đ`, `COMPLETED`, ngày VN `2026-11-29`) và đơn không topping/ghi chú (`id=1046`, `201`, `29.000đ`); tồn kho B1 trước/sau tạo đơn khớp hệt nhau (`3` nguyên liệu không tự trừ); giỏ rỗng/size sai/số lượng `0`/`-1`/`1000`/giá lạ từ client/topping `4` phần/trùng topping/món tắt bán/2 ghi chú cùng nhóm đều trả `400`; topping biên `3` phần trả `201` (`53.000đ`); Employee B xem đơn Employee A trả `404`. |
| **P05 (5/5)** | `TC-ADJ-01`–`05` | Employee báo sai đơn `1045` (`200`) giữ nguyên `COMPLETED`, `hasPendingReport=true`, doanh thu giữ nguyên `51.000đ`; báo sai trùng (`409`), thiếu lý do (`400`), báo sai đơn hủy (`409`) đều bị chặn; BranchAdmin 01 sửa đơn lên 2 ly có lý do (`200`, `102.000đ`, `hasPending=false`, có lịch sử `OrderAdjustment`); hủy đơn có lý do (`200`, `CANCELLED`, doanh thu về `0đ`); thiếu lý do (`400`), hủy lại đơn hủy (`409`), BranchAdmin 02 hủy đơn B1 (`403`) đều bị chặn. |
| **P06 (5/5)** | `TC-STK-01`–`05` | `TC-STK-01` (`StockTransactionIntegrationTests` Pass trong `t07-dotnet-test.trx`, tính 1 ca tích hợp); nhập thủ công `+2` trên nguyên liệu `id=2` tăng tồn `7,000 -> 9,000` (`200`, lưu lịch sử); xuất `0`/`-1`/`10` (vượt tồn) bị chặn `400` giữ nguyên `9,000`; Owner ghi kho/BA01 ghi B2/Employee A chưa cấp quyền xuất đều trả `403`; xuất đúng `9,000` đưa tồn về `0,000` (`200`), xuất tiếp `1` bị chặn `400`, sau đó hoàn lại `7,000`. |
| **P07 (3/4)** | `TC-REV-01`–`03` | Owner & BranchAdmin 01 khớp số liệu B1, BA01 lọc B2 trả `403`; đối chiếu trọn vòng đời đơn `1045`: gốc `0đ` -> tạo `+51.000đ` -> báo sai vẫn `51.000đ` -> sửa 2 ly `102.000đ` -> hủy về `0đ`. |
| **P08 (2/3)** | `TC-ORG-01`–`02` | SystemAdmin tạo tài khoản thử `sqa.ba.221932` (`id=15`, `200`), đăng nhập khi active (`200`), vô hiệu hóa (`200`), đăng nhập lại bị từ chối `401`; BranchAdmin 01 sửa và khôi phục hồ sơ `demo.employee.a` (`200/200`); gán chi nhánh thứ 2 cho Employee A đang có phân công hiệu lực bị chặn `409`. |

---

## 5. Danh sách 8 ca chưa hoàn tất (`4 Blocked` + `4 Not Run`) và điều kiện gỡ chặn

| Mã ca | Trạng thái | Nguyên nhân cụ thể | Việc cần làm / người phối hợp |
|---|---|---|---|
| **TC-ORG-03** | `Blocked` | Chờ nhóm trưởng/BA xác nhận danh sách trường được sửa của `FR-06` theo câu hỏi `Q-02` (T02); hiện `PUT /api/management/branches/{id}` chỉ mở cho `SYSTEM_ADMIN`. | Thuận / Thuần chốt `Q-02`. |
| **TC-NFR-02** | `Blocked` | Chưa có thiết bị Android thật và chưa chốt danh sách phiên bản trình duyệt mục tiêu theo `Q-06`. | Nhóm chốt phiên bản & thiết bị Android thật (hoặc xác nhận giới hạn giả lập). |
| **TC-NFR-03** | `Blocked` | Chưa tổ chức lượt đo Usability thực tế với 3 người kiểm thử nội bộ (`<= 2` phút) theo `Q-05`. | Nhóm trưởng sắp lịch 3 thành viên thử và bấm giờ thật. |
| **TC-NFR-04** | `Blocked` | Chưa có xác nhận môi trường được phép chạy tải 10 người dùng đồng thời theo `Q-04`. | Khang / chủ môi trường xác nhận điều kiện hoặc giữ `Blocked` ngoài phạm vi môi trường dùng chung. |
| **TC-ORD-01** | `Not Run` | Mới có `CartTests` unit test Pass (`t07-dotnet-test.trx`), chưa chạy lượt bấm giỏ hàng trực tiếp trên trình duyệt thật ở `a7f0115`. | Thành chạy lượt kiểm thử trình duyệt Web trên `a7f0115` và chụp ảnh. |
| **TC-ORD-09** | `Not Run` | Phần rollback DB đã Pass (`OrderTransactionIntegrationTests`), nhưng chưa chạy lại fault-proxy timeout/401/double-click trên giao diện ở `a7f0115`. | Thành chạy kịch bản fault-proxy UI cục bộ và lưu ảnh/log. |
| **TC-REV-04** | `Not Run` | Phần ranh giới ngày VN đã Pass ở `RevenueIntegrationTests`, nhưng phần UI rỗng/lỗi mạng có nút Thử lại chưa chạy trên trình duyệt; ghi nhận riêng `BUG-T07-01`. | Thành chạy kiểm UI rỗng/lỗi tải trên `a7f0115`. |
| **TC-NFR-01** | `Not Run` | Chưa chạy lượt đo responsive `360/768/1366px` mới trên commit `a7f0115` trong đồ án SQA/QC. | Thành chạy kiểm responsive trên Chrome/Edge tại `a7f0115` và lưu bộ ảnh minh chứng mới. |

---

## 6. Danh mục tệp minh chứng bàn giao cho T08, T09 và T13

1. `do-an/tasks/T07/T07_KetQuaKiemThu_47TC.csv` — Bảng kết quả 47 ca đúng cấu trúc cột `CaseId`, `RunId`, `RequirementId`, `CommitSha`, `Environment`, `ExecutedAtVN`, `Status`, `ActualResult`, `EvidencePath`, `BugOrNote` để Khang nhập vào dashboard `T13` và đối chiếu `T08`.
2. `do-an/tasks/T07/evidence/T07-ApiSql-Execution-2026-11-29.json` & `.txt` — Nhật ký 38 ca API + SQL đã khử toàn bộ mật khẩu và JWT token.
3. `do-an/tasks/T07/evidence/T07-Build-Release.txt` — Log build Release `0 Warning(s), 0 Error(s)` tại commit `a7f0115`.
4. `do-an/tasks/T07/evidence/T07-DotnetTest-Summary.txt` & `t07-dotnet-test.trx` — Kết quả `126 Passed / 2 Failed` (kèm stack trace `BUG-T07-01` và bằng chứng Pass của `TC-STK-01`).
