# T05 — Thiết kế bộ Test Case và Ma trận truy vết (RTM) — BranchFlow

## 1. Thông tin tài liệu và căn cứ đối chiếu

- **Học phần:** Đảm bảo và Kiểm soát Chất lượng Phần mềm (SQA/QC) — UEH, Nhóm 7.
- **Công việc:** T05 (`KAN-4`) — Thiết kế bộ test case.
- **Người phụ trách:** Nguyễn Công Thành (nhánh cá nhân: `nguyen-cong-thanh`).
- **Ngày lập:** 29/11/2026 (hạn nội bộ: 25/11/2026 — ghi nhận lập sau hạn do đồng bộ đầu vào T01 bản 28/11, T02 v0.1 ngày 29/11 và T06 cập nhật 29/11).
- **Trạng thái tài liệu:** Bản thiết kế chờ nhóm trưởng rà soát; **toàn bộ 47 ca kiểm thử đang ở trạng thái `Not Run` (Chưa chạy)** và chưa phải bằng chứng kiểm thử thực thi.
- **Căn cứ đầu vào đã đối chiếu:**
  - `T01` (`KAN-1`): *Phạm vi và đối tượng kiểm thử BranchFlow* (cập nhật 28/11/2026 — xác định 8 nhóm chức năng `P01–P08` và phần giới hạn phạm vi).
  - `T02` (`KAN-2`): *Thu thập yêu cầu và tiêu chí chất lượng BranchFlow v0.1* (29/11/2026 — phân loại 39 FR gốc thành 20 giữ lại, 11 làm rõ theo MVP, 8 hoãn; cùng 8 NFR `NFR-01`–`NFR-08`).
  - `T06` (`KAN-5`): *Môi trường và dữ liệu kiểm thử BranchFlow* (22/11 & cập nhật 29/11/2026 — tài khoản thử 4 vai trò và quy tắc sử dụng dữ liệu demo).
  - `docs/mvp-scope.md` của mã nguồn BranchFlow (phạm vi MVP đến 26/11/2026).

> **Nguyên tắc thực thi cho bước T07 (bắt buộc tuân thủ):**
> - Chỉ ghi `Pass` khi đã chạy đủ tiêu chí trên build/commit, môi trường và dữ liệu được ghi rõ kèm bằng chứng thật (ảnh chụp/log đã khử mật khẩu và token).
> - Phân biệt rõ 4 trạng thái: `Pass`, `Fail`, `Blocked` (thiếu điều kiện chạy), `Not Run` (chưa chạy).
> - Theo quy ước tại T02 và T05: bài kiểm thử tích hợp kho trước đây chỉ được tính là **1 ca tích hợp (`TC-STK-01`)**, không tách thành 5 ca `Pass` riêng; các ca kho đơn lẻ khác giữ `Not Run` cho đến khi thực thi độc lập.
> - Không đưa các chức năng đã hoãn (bảng lương, điều chuyển, kiểm kê/duyệt phiếu) vào mẫu số nghiệm thu MVP.

---

## 2. Môi trường, tài khoản và dữ liệu thử tham chiếu (theo T01 & T06)

### 2.1. Hai môi trường kiểm thử dự kiến

| Môi trường | Cấu hình tham chiếu | Lưu ý khi chạy T07 |
|---|---|---|
| **Local (phát triển/kiểm thử)** | `.NET 10.0.403`, SQL Server Express, CSDL `BranchFlow_Test` | Phải ghi rõ commit SHA và trạng thái seed trước mỗi lượt chạy. |
| **Public Demo (Azure)** | Web `branchflow-team-web-khang153.azurewebsites.net`, API `branchflow-team-api-khang153.azurewebsites.net` | Phải xác nhận SHA deploy hiện hành từ chủ triển khai; đọc lại catalog và tồn kho trước khi chạy; **không xóa/reset dữ liệu dùng chung**. |

### 2.2. Tài khoản mẫu 4 vai trò (không lưu mật khẩu trong tài liệu)

| Vai trò | Tên đăng nhập thử | Phạm vi dữ liệu theo T06 |
|---|---|---|
| `OWNER` | `demo.owner` | Chỉ xem toàn chuỗi (`BF-DEMO-01`, `02`, `03`); không có quyền ghi nghiệp vụ. |
| `SYSTEM_ADMIN` (Admin Tổng) | `demo.systemadmin` | Quản trị chi nhánh, tài khoản, phân công, menu tổng và xem/quản lý toàn chuỗi. |
| `BRANCH_ADMIN` (Admin Chi nhánh) | `demo.branchadmin.01` | Quản lý trong phạm vi `BF-DEMO-01` (ID 1); không được truy cập `BF-DEMO-02` (ID 2). |
| `EMPLOYEE` | `demo.employee.a` | Bán hàng, xem đơn và báo sai tại `BF-DEMO-01` (ID 1); ngoài quyền `BF-DEMO-02` (ID 2). |

- **Quy ước dữ liệu chạy thử:** Trước khi chạy các ca tạo đơn/kho trên môi trường dùng chung, phải đọc lại `ProductSizeId`, `ToppingId`, giá bán và số tồn hiện hành (không mặc định ID/giá ngày 22/11 còn nguyên). Mọi lý do báo sai/sửa/hủy đơn thử dùng tiền tố `SQA-CT-YYYYMMDD` để phân biệt và đối chiếu doanh thu; hủy sạch đơn giả lập sau lượt thử theo hướng dẫn T06.

---

## 3. Tóm tắt cơ cấu bộ 47 Test Case

| Nhóm phạm vi (T01) | Số ca | Phân loại tình huống | Yêu cầu liên kết (T02) | Trạng thái tại T05 |
|---|---:|---|---|---|
| **P01 — Đăng nhập & phiên** | 5 | 2 Thành công, 2 Sai dữ liệu, 1 Bảo mật/Biên | `FR-01`, `FR-04`, `FR-07`, `NFR-01` | `Not Run` (5/5) |
| **P02 — Phân quyền & chi nhánh** | 6 | 1 Thành công, 5 Trái quyền/Bảo mật | `FR-02`, `FR-03`, `FR-05`, `FR-08`, `FR-14`, `NFR-02` | `Not Run` (6/6) |
| **P03 — Menu, size & topping** | 5 | 4 Thành công, 1 Trái quyền | `FR-09`, `FR-10`, `FR-11`, `FR-12`, `FR-13` | `Not Run` (5/5) |
| **P04 — Tạo đơn & tra cứu đơn** | 10 | 4 Thành công, 4 Sai dữ liệu/Lỗi, 2 Biên | `FR-12`, `FR-14`–`FR-19`, `FR-23`, `NFR-02`, `NFR-05` | `Not Run` (10/10) |
| **P05 — Báo sai, sửa & hủy đơn** | 5 | 3 Thành công, 2 Sai dữ liệu/Trái quyền | `FR-19`, `FR-20`, `FR-34`, `FR-35`, `FR-38`, `NFR-02` | `Not Run` (5/5) |
| **P06 — Nhập/xuất kho thủ công** | 5 | 2 Thành công (gồm 1 ca tích hợp), 2 Biên, 1 Trái quyền | `FR-21`, `FR-22`, `FR-23`, `FR-25`, `NFR-02`, `NFR-05`, `NFR-08` | `Not Run` (5/5) |
| **P07 — Doanh thu** | 4 | 3 Thành công, 1 Biên ngày VN & trạng thái rỗng/lỗi | `FR-26`, `FR-27`, `FR-28`, `FR-38`, `NFR-02` | `Not Run` (4/4) |
| **P08 — Chi nhánh & nhân viên** | 3 | 2 Thành công/Biên, 1 Chờ làm rõ `Q-02` | `FR-06`, `FR-07`, `FR-33`, `NFR-08` | `Not Run` (3/3) |
| **NFR — Giao diện, tương thích, sử dụng, tải** | 4 | Responsive, Tương thích, Usability, Hiệu năng | `NFR-03`, `NFR-04`, `NFR-06`, `NFR-07` | `Not Run` (4/4) |
| **Tổng cộng trong phạm vi MVP** | **47** | Đủ Thành công / Sai dữ liệu / Biên / Trái quyền | **31/31 FR MVP & 8/8 NFR** | **`Not Run` (47/47)** |

---

## 4. Chi tiết bộ 47 Test Case (Phạm vi MVP)

*(Quy ước cột cho bước thực thi T07: mỗi ca sau khi chạy sẽ bổ sung Thực tế, Trạng thái `Pass/Fail/Blocked/Not Run`, Phiên bản/Môi trường và Mã minh chứng/Bug ID vào tệp nhật ký `T05_TestCases_BranchFlow.csv`.)*

### Nhóm P01 — Đăng nhập, phiên làm việc và bảo mật mật khẩu (5 ca)

- **TC-AUTH-01 — Đăng nhập hợp lệ đủ 4 vai trò**
  - **Loại / Ưu tiên:** Thành công (Positive) | Cao | **Liên kết:** `P01`, `FR-01`
  - **Tiền điều kiện:** Hệ thống Web/API hoạt động; 4 tài khoản demo đang ở trạng thái kích hoạt.
  - **Dữ liệu thử:** Lần lượt `demo.owner`, `demo.systemadmin`, `demo.branchadmin.01`, `demo.employee.a` với mật khẩu hợp lệ (cấp qua kênh riêng).
  - **Bước thực hiện:** (1) Mở trang `/login`; (2) Nhập tên đăng nhập và mật khẩu của từng tài khoản; (3) Bấm Đăng nhập và kiểm tra trang đích + gọi `/api/auth/me`.
  - **Kết quả mong đợi:** Cả 4 tài khoản đăng nhập thành công (`200 OK`), hiển thị đúng tên và mã vai trò tương ứng, điều hướng đúng màn hình của vai trò.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-AUTH-02 — Đăng nhập sai mật khẩu hoặc tài khoản không tồn tại**
  - **Loại / Ưu tiên:** Sai dữ liệu (Negative) | Cao | **Liên kết:** `P01`, `FR-01`, `NFR-01`
  - **Tiền điều kiện:** Chưa đăng nhập.
  - **Dữ liệu thử:** (a) `demo.employee.a` + mật khẩu sai; (b) tài khoản không tồn tại `demo.unknown.999` + mật khẩu bất kỳ; (c) bỏ trống tên đăng nhập hoặc mật khẩu.
  - **Bước thực hiện:** (1) Mở `/login`; (2) Nhập lần lượt 3 bộ dữ liệu sai và gửi form; (3) Kiểm tra phản hồi HTTP/UI.
  - **Kết quả mong đợi:** Hệ thống từ chối xác thực (`400`/`401`), hiển thị thông báo lỗi rõ ràng, không cấp access/refresh token và không lộ mật khẩu hay thông tin nhạy cảm.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-AUTH-03 — Tài khoản bị vô hiệu hóa không thể đăng nhập**
  - **Loại / Ưu tiên:** Sai dữ liệu (Negative) | Cao | **Liên kết:** `P01`, `FR-01`, `FR-07`, `FR-33`
  - **Tiền điều kiện:** Trên môi trường thử local (`BranchFlow_Test`), có 1 tài khoản Employee/Admin Chi nhánh bị đặt `IsActive = 0`.
  - **Dữ liệu thử:** Tài khoản bị khóa + mật khẩu đúng trước khi khóa.
  - **Bước thực hiện:** (1) Mở `/login` hoặc gọi `POST /api/auth/login`; (2) Nhập tài khoản đã vô hiệu hóa; (3) Quan sát phản hồi.
  - **Kết quả mong đợi:** API từ chối đăng nhập (`401`/`403`), không cấp phiên mới, giao diện báo tài khoản không khả dụng.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-AUTH-04 — Đăng xuất thu hồi phiên và chặn truy cập bằng phiên cũ**
  - **Loại / Ưu tiên:** Thành công (Positive) | Cao | **Liên kết:** `P01`, `FR-04`
  - **Tiền điều kiện:** Đã đăng nhập thành công bằng `demo.employee.a`.
  - **Dữ liệu thử:** Phiên đăng nhập hiện tại (cookie Web và refresh token).
  - **Bước thực hiện:** (1) Bấm Đăng xuất trên giao diện; (2) Truy cập lại URL cần đăng nhập (ví dụ `/orders/create`) hoặc gọi `POST /api/auth/refresh` bằng refresh token vừa thu hồi.
  - **Kết quả mong đợi:** Chuyển về `/login` với thông báo đã đăng xuất; truy cập URL bảo vệ bị chuyển về `/login`; gọi refresh bằng token đã thu hồi bị từ chối `401`.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-AUTH-05 — Kiểm tra mật khẩu không lưu rõ trong CSDL và không trả trong phản hồi**
  - **Loại / Ưu tiên:** Bảo mật (Security) | Cao | **Liên kết:** `P01`, `NFR-01`
  - **Tiền điều kiện:** Có quyền đọc CSDL thử `BranchFlow_Test` (local) và log response đã khử bí mật.
  - **Dữ liệu thử:** Tài khoản `demo.employee.a` (đã đăng nhập) và bảng `dbo.AppUser`.
  - **Bước thực hiện:** (1) Kiểm tra cột lưu mật khẩu trong `dbo.AppUser`; (2) Kiểm tra response của `/api/auth/login`, `/api/auth/me` và danh sách nhân viên.
  - **Kết quả mong đợi:** Mật khẩu trong CSDL ở dạng hash có muối (không trùng chuỗi rõ); không có API nào trả trường mật khẩu hay chuỗi hash về client.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

---

### Nhóm P02 — Phân quyền 4 vai trò và cô lập dữ liệu theo chi nhánh (6 ca)

- **TC-RBAC-01 — Owner chỉ đọc toàn chuỗi, bị chặn mọi thao tác ghi nghiệp vụ**
  - **Loại / Ưu tiên:** Trái quyền (Security) | Cao | **Liên kết:** `P02`, `FR-02`, `FR-03`, `FR-08`, `NFR-02`
  - **Tiền điều kiện:** Đăng nhập bằng `demo.owner`.
  - **Dữ liệu thử:** Các endpoint đọc (chi nhánh, nhân viên, đơn, kho, doanh thu) và các endpoint ghi (`POST /api/orders`, tạo/sửa chi nhánh, nhập/xuất kho, sửa/hủy đơn, sửa menu).
  - **Bước thực hiện:** (1) Mở các màn hình xem toàn chuỗi bằng tài khoản Owner; (2) Thử gửi request ghi trực tiếp tới API tạo đơn, nhập kho, quản trị chi nhánh/tài khoản.
  - **Kết quả mong đợi:** Đọc được dữ liệu 3 chi nhánh ở chế độ chỉ đọc (không có nút tạo/sửa/xóa nghiệp vụ); mọi API ghi đều bị server từ chối `403 Forbidden`.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-RBAC-02 — Employee truy cập chéo chi nhánh ngoài phân công bị từ chối ở server**
  - **Loại / Ưu tiên:** Trái quyền (Security) | Cao | **Liên kết:** `P02`, `FR-02`, `FR-03`, `FR-14`, `NFR-02`
  - **Tiền điều kiện:** Đăng nhập bằng `demo.employee.a` (chỉ được phân công tại `BF-DEMO-01`, ID 1).
  - **Dữ liệu thử:** `branchId = 2` (`BF-DEMO-02` ngoài phạm vi).
  - **Bước thực hiện:** (1) Gọi `GET /api/order-menu?branchId=2`; (2) Gửi `POST /api/orders` với `branchId = 2`; (3) Thử truy cập URL màn hình/kho của chi nhánh 2.
  - **Kết quả mong đợi:** Server trả `403 Forbidden` cho cả đọc menu và tạo đơn ngoài chi nhánh; không rò dữ liệu chi nhánh 2.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-RBAC-03 — Admin Chi nhánh chỉ xem và thao tác trong chi nhánh được giao**
  - **Loại / Ưu tiên:** Trái quyền (Security) | Cao | **Liên kết:** `P02`, `FR-03`, `FR-05`, `NFR-02`
  - **Tiền điều kiện:** Đăng nhập bằng `demo.branchadmin.01` (phạm vi `BF-DEMO-01`, ID 1).
  - **Dữ liệu thử:** Yêu cầu đọc danh sách chi nhánh và thử gọi API đơn hàng/kho/nhân sự/doanh thu của `branchId = 2` (`BF-DEMO-02`).
  - **Bước thực hiện:** (1) Kiểm tra danh sách chi nhánh hiển thị cho `demo.branchadmin.01`; (2) Gửi request đọc hoặc sửa dữ liệu thuộc `branchId = 2`; (3) Thử tạo chi nhánh mới hoặc phân công Admin.
  - **Kết quả mong đợi:** Chỉ thấy `BF-DEMO-01`; mọi yêu cầu truy cập `BF-DEMO-02` hoặc tác vụ cấp Admin Tổng đều bị từ chối `403 Forbidden`.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-RBAC-04 — Các vai trò ngoài Employee không được phép tạo đơn bán hàng**
  - **Loại / Ưu tiên:** Trái quyền (Security) | Cao | **Liên kết:** `P02`, `FR-02`, `NFR-02`
  - **Tiền điều kiện:** Đã lấy access token hợp lệ của `demo.owner`, `demo.systemadmin`, `demo.branchadmin.01`.
  - **Dữ liệu thử:** Payload tạo đơn hợp lệ tại `branchId = 1`.
  - **Bước thực hiện:** Gửi `POST /api/orders` lần lượt bằng token của Owner, Admin Tổng và Admin Chi nhánh.
  - **Kết quả mong đợi:** Cả 3 vai trò đều bị chặn `403 Forbidden` do endpoint yêu cầu vai trò `EMPLOYEE`; không có bản ghi `SalesOrder` mới được tạo.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-RBAC-05 — Gọi API nghiệp vụ không có token xác thực bị từ chối 401**
  - **Loại / Ưu tiên:** Bảo mật (Security) | Cao | **Liên kết:** `P02`, `FR-01`, `NFR-02`
  - **Tiền điều kiện:** Không gửi header `Authorization` hoặc gửi JWT sai chữ ký/hết hạn.
  - **Dữ liệu thử:** Các endpoint `/api/auth/me`, `/api/branches/accessible`, `/api/order-menu?branchId=1`, `POST /api/orders`, API kho và doanh thu.
  - **Bước thực hiện:** Gửi lần lượt các HTTP request ẩn danh hoặc kèm token giả mạo.
  - **Kết quả mong đợi:** Tất cả đều trả `401 Unauthorized`, không trả dữ liệu nghiệp vụ.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-RBAC-06 — Admin Tổng truy cập hợp lệ dữ liệu quản trị toàn chuỗi**
  - **Loại / Ưu tiên:** Thành công (Positive) | Trung bình | **Liên kết:** `P02`, `FR-02`, `FR-03`
  - **Tiền điều kiện:** Đăng nhập bằng `demo.systemadmin`.
  - **Dữ liệu thử:** Toàn bộ 3 chi nhánh (`BF-DEMO-01`, `02`, `03`).
  - **Bước thực hiện:** (1) Mở màn hình quản lý chi nhánh, nhân sự, menu tổng, kho và doanh thu; (2) Kiểm tra danh sách chi nhánh khả dụng qua `/api/branches/accessible`.
  - **Kết quả mong đợi:** Hiển thị đủ 3 chi nhánh và cho phép thực hiện các thao tác quản trị trong phạm vi quyền Admin Tổng.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

---

### Nhóm P03 — Quản lý Menu, Size, Topping và trạng thái bán theo chi nhánh (5 ca)

- **TC-MENU-01 — Admin Tổng quản lý sản phẩm chung, size, giá chuẩn và topping**
  - **Loại / Ưu tiên:** Thành công (Positive) | Cao | **Liên kết:** `P03`, `FR-09`, `FR-10`, `FR-11`
  - **Tiền điều kiện:** Đăng nhập bằng `demo.systemadmin` trên môi trường thử (ưu tiên `BranchFlow_Test` local để không làm bẩn catalog demo chung).
  - **Dữ liệu thử:** Món thử `SQA-Test-TraDao`, 2 size (`M`: `25.000đ`, `L`: `32.000đ`), 1 topping `SQA-Test-Thach` (`6.000đ`, `MaxQuantity = 3`).
  - **Bước thực hiện:** (1) Tạo sản phẩm mới cùng 2 size và giá chuẩn; (2) Tạo/cập nhật topping và giá cộng thêm; (3) Tải lại trang và đọc lại qua API.
  - **Kết quả mong đợi:** Món, size, giá chuẩn và topping lưu thành công và hiển thị đúng giá trị đã nhập.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-MENU-02 — Sản phẩm ngừng bán ở menu tổng không còn xuất hiện ở menu chi nhánh**
  - **Loại / Ưu tiên:** Thành công (Positive) | Cao | **Liên kết:** `P03`, `FR-09`
  - **Tiền điều kiện:** Có 1 món thử đang bật bán (từ `TC-MENU-01` trên `BranchFlow_Test`).
  - **Dữ liệu thử:** Món `SQA-Test-TraDao` chuyển sang trạng thái ngừng bán.
  - **Bước thực hiện:** (1) Admin Tổng ngừng bán món thử; (2) Đăng nhập `demo.employee.a` gọi `GET /api/order-menu?branchId=1` và mở màn hình bán hàng.
  - **Kết quả mong đợi:** Món ngừng bán không còn xuất hiện trong danh sách chọn món của Employee tại chi nhánh.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-MENU-03 — Admin Chi nhánh bật/tắt món theo chi nhánh không ảnh hưởng chi nhánh khác**
  - **Loại / Ưu tiên:** Thành công (Positive) | Cao | **Liên kết:** `P03`, `FR-12`
  - **Tiền điều kiện:** Món thử đang bật bán ở cả `BF-DEMO-01` và `BF-DEMO-02` (trên `BranchFlow_Test`).
  - **Dữ liệu thử:** Tắt 1 món thử tại `BF-DEMO-01` bằng `demo.branchadmin.01`.
  - **Bước thực hiện:** (1) Admin Chi nhánh 01 tắt món thử; (2) Kiểm tra menu bán hàng của `BF-DEMO-01` và đối chiếu trạng thái món đó ở `BF-DEMO-02`; (3) Bật lại sau khi kiểm tra.
  - **Kết quả mong đợi:** Món biến mất khỏi menu bán của `BF-DEMO-01` nhưng vẫn đang bán bình thường ở `BF-DEMO-02`.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-MENU-04 — Employee xem menu đúng theo chi nhánh được phân công**
  - **Loại / Ưu tiên:** Thành công (Positive) | Cao | **Liên kết:** `P03`, `FR-13`
  - **Tiền điều kiện:** Đăng nhập bằng `demo.employee.a` (`BF-DEMO-01`).
  - **Dữ liệu thử:** Menu hiện hành của `BF-DEMO-01` (đọc trực tiếp tại thời điểm chạy T07).
  - **Bước thực hiện:** (1) Mở màn hình tạo đơn `/orders/create`; (2) Đối chiếu danh mục, tên món, size, giá bán, topping và nhóm ghi chú với dữ liệu từ `GET /api/order-menu?branchId=1`.
  - **Kết quả mong đợi:** Giao diện hiển thị khớp 100% với API menu của `BF-DEMO-01`, không hiện món đã tắt bán.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-MENU-05 — Admin Chi nhánh không được sửa giá chuẩn hoặc tạo món ở danh mục tổng**
  - **Loại / Ưu tiên:** Trái quyền (Security) | Trung bình | **Liên kết:** `P03`, `FR-02`, `FR-09`, `FR-12`, `NFR-02`
  - **Tiền điều kiện:** Đăng nhập bằng `demo.branchadmin.01`.
  - **Dữ liệu thử:** Yêu cầu thêm sản phẩm mới hoặc đổi giá chuẩn toàn hệ thống qua UI/API quản trị menu tổng.
  - **Bước thực hiện:** (1) Kiểm tra UI chỉ cho phép bật/tắt trạng thái bán tại chi nhánh; (2) Gửi trực tiếp request tạo/sửa giá sản phẩm tổng bằng token Admin Chi nhánh.
  - **Kết quả mong đợi:** Giao diện không hiển thị quyền sửa giá chuẩn; server từ chối `403 Forbidden`.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

---

### Nhóm P04 — Tạo đơn, giỏ hàng, tính giá từ DB và tra cứu đơn của Employee (10 ca)

- **TC-ORD-01 — Chọn size, chỉnh sửa giỏ hàng trước khi xác nhận đơn**
  - **Loại / Ưu tiên:** Thành công (Positive) | Cao | **Liên kết:** `P04`, `FR-15`, `FR-17`
  - **Tiền điều kiện:** `demo.employee.a` đang ở màn hình tạo đơn của `BF-DEMO-01`.
  - **Dữ liệu thử:** Chọn 1 món có từ 2 size trở lên (đọc từ menu hiện hành), tăng số ly từ 1 lên 2, đổi size, thêm món thứ 2 rồi xóa món thứ 2.
  - **Bước thực hiện:** (1) Chọn món và thay đổi size; (2) Thêm vào giỏ, tăng/giảm số lượng và xóa 1 dòng; (3) Kiểm tra tổng tiền tạm tính và kiểm tra danh sách đơn đã lưu (`/orders/mine`).
  - **Kết quả mong đợi:** Đổi size làm giá cập nhật đúng theo size; tổng tiền giỏ thay đổi tức thì; chưa phát sinh bản ghi `SalesOrder` nào trước khi bấm xác nhận cuối.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ORD-02 — Tạo đơn hợp lệ có size, nhiều topping và ghi chú; tính giá hoàn toàn từ CSDL**
  - **Loại / Ưu tiên:** Thành công (Positive) | Cao | **Liên kết:** `P04`, `FR-14`, `FR-16`, `FR-18`
  - **Tiền điều kiện:** `demo.employee.a` đã đọc menu hiện hành của `BF-DEMO-01`.
  - **Dữ liệu thử:** (a) 1 dòng món hợp lệ + 2 topping (số lượng 1 và 2) + 1 ghi chú hợp lệ; (b) 1 dòng món hợp lệ bỏ trống topping và ghi chú (`[]`).
  - **Bước thực hiện:** (1) Thêm món vào giỏ và bấm Xác nhận tạo đơn; (2) Ghi nhận mã đơn, tổng tiền, trạng thái từ phản hồi `201 Created`; (3) Mở chi tiết đơn để kiểm tra snapshot tên/giá và ngày nghiệp vụ.
  - **Kết quả mong đợi:** Trả `201 Created`, cấp mã đơn duy nhất, `Status = COMPLETED`, `BusinessDate` theo ngày Việt Nam (UTC+7), tổng tiền bằng `(giá size + tổng giá topping) × số ly` theo giá DB; trường hợp bỏ trống topping/ghi chú vẫn lưu hợp lệ.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ORD-03 — Từ chối tạo đơn khi giỏ rỗng, thiếu size hoặc số lượng ly không hợp lệ**
  - **Loại / Ưu tiên:** Sai dữ liệu (Negative) | Cao | **Liên kết:** `P04`, `FR-15`, `FR-18`
  - **Tiền điều kiện:** `demo.employee.a` đã đăng nhập.
  - **Dữ liệu thử:** (a) `items: []`; (b) `productSizeId: 0` hoặc `999999`; (c) `quantity: 0` và `quantity: -1`.
  - **Bước thực hiện:** (1) Kiểm tra trên UI không cho thêm món khi chưa chọn size / không cho xác nhận khi giỏ rỗng; (2) Gửi lần lượt các payload không hợp lệ tới `POST /api/orders`.
  - **Kết quả mong đợi:** API trả `400 Bad Request` kèm thông báo lỗi rõ ràng; không tạo bản ghi đơn và không làm nhảy số thứ tự mã đơn (`DailySequence`).
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ORD-04 — Kiểm tra giá trị biên topping (3 phần hợp lệ; 4 phần hoặc trùng ID bị chặn)**
  - **Loại / Ưu tiên:** Giá trị biên (Boundary) | Cao | **Liên kết:** `P04`, `FR-16`
  - **Tiền điều kiện:** `demo.employee.a` đã đọc `ToppingId` hợp lệ tại `BF-DEMO-01` (có `MaxQuantity = 3`).
  - **Dữ liệu thử:** (a) `topping.quantity = 3` (biên trên hợp lệ); (b) `topping.quantity = 4` (vượt biên); (c) danh sách toppings chứa trùng 2 lần cùng 1 `ToppingId`.
  - **Bước thực hiện:** Gửi lần lượt 3 trường hợp qua UI/API `POST /api/orders`.
  - **Kết quả mong đợi:** Trường hợp (a) thành công `201` và tính đúng tiền `3 × unitPrice`; trường hợp (b) và (c) bị từ chối `400 Bad Request`.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ORD-05 — Giá trị biên số lượng ly và chặn trường giá lạ do client tự chèn**
  - **Loại / Ưu tiên:** Giá trị biên & Bảo mật (Boundary/Security) | Cao | **Liên kết:** `P04`, `FR-16`, `FR-18`
  - **Tiền điều kiện:** `demo.employee.a` đã đăng nhập.
  - **Dữ liệu thử:** (a) `quantity = 1000` (vượt trần 999); (b) payload hợp lệ nhưng chèn thêm trường lạ `"unitPrice": 1` hoặc `"totalAmount": 1000` trong JSON body.
  - **Bước thực hiện:** Gửi lần lượt 2 payload tới `POST /api/orders`.
  - **Kết quả mong đợi:** Cả hai đều bị từ chối `400 Bad Request` (DTO contract chặn trường lạ bằng `JsonUnmappedMemberHandling.Disallow`, không tin giá client).
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ORD-06 — Từ chối tạo đơn với món hoặc topping đã tắt bán tại chi nhánh**
  - **Loại / Ưu tiên:** Sai dữ liệu (Negative) | Cao | **Liên kết:** `P04`, `FR-12`, `FR-18`
  - **Tiền điều kiện:** Có 1 `ProductSizeId` hoặc `ToppingId` đang bị tắt bán tại `BF-DEMO-01` (trên `BranchFlow_Test` hoặc xác nhận từ T06).
  - **Dữ liệu thử:** Payload `POST /api/orders` trỏ trực tiếp vào `ProductSizeId` / `ToppingId` đã tắt bán.
  - **Bước thực hiện:** Gửi `POST /api/orders` bằng `demo.employee.a`.
  - **Kết quả mong đợi:** API từ chối `400 Bad Request` với thông báo món/topping không còn được bán tại chi nhánh; không lưu đơn.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ORD-07 — Từ chối lựa chọn ghi chú không hợp lệ hoặc vượt giới hạn nhóm**
  - **Loại / Ưu tiên:** Sai dữ liệu (Negative) | Trung bình | **Liên kết:** `P04`, `FR-16`
  - **Tiền điều kiện:** Đọc `NoteGroups` từ `GET /api/order-menu?branchId=1`.
  - **Dữ liệu thử:** (a) `noteOptionIds` chứa 2 ID thuộc cùng 1 nhóm ghi chú; (b) `noteOptionIds` chứa ID không tồn tại (`999999`) hoặc `<= 0`.
  - **Bước thực hiện:** Gửi lần lượt 2 payload tới `POST /api/orders`.
  - **Kết quả mong đợi:** API từ chối `400 Bad Request`; không lưu đơn. *(Lưu ý: nếu dữ liệu có nhóm `MaxSelections > 1`, đối chiếu thêm quan sát `QS-05` của Walkthrough).*
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ORD-08 — Employee chỉ xem được đơn do chính mình tạo, bị chặn xem đơn người khác**
  - **Loại / Ưu tiên:** Thành công & Bảo mật (Positive/Security) | Cao | **Liên kết:** `P04`, `FR-19`, `NFR-02`
  - **Tiền điều kiện:** Có đơn do `demo.employee.a` tạo và ít nhất 1 đơn của nhân viên/chi nhánh khác trong CSDL.
  - **Dữ liệu thử:** Lọc theo mã đơn/ngày tại `/orders/mine` và gọi `GET /api/orders/{foreignOrderId}`.
  - **Bước thực hiện:** (1) Mở `/orders/mine` kiểm tra đơn vừa tạo hiển thị đúng; (2) Thử tìm theo mã đơn và ngày Việt Nam; (3) Gọi trực tiếp `/api/orders/{foreignOrderId}`.
  - **Kết quả mong đợi:** Thấy đúng các đơn của `demo.employee.a`; truy cập đơn ngoài phạm vi trả `404`/`403` và không lộ thông tin đơn khác.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ORD-09 — Ổn định giao dịch và xử lý lỗi mạng/hết phiên khi tạo đơn**
  - **Loại / Ưu tiên:** Ổn định/Lỗi (Negative/Fault) | Cao | **Liên kết:** `P04`, `FR-18`, `NFR-05`
  - **Tiền điều kiện:** Chạy trên môi trường local có kiểm soát (hoặc fault proxy kiểm thử trong repo) với `demo.employee.a`.
  - **Dữ liệu thử:** (a) Giả lập lỗi lưu DB trong transaction; (b) Giả lập timeout/`401` khi gửi `POST /api/orders` từ UI; (c) Nhấn đúp nhanh nút Xác nhận tạo đơn.
  - **Bước thực hiện:** Thực hiện từng kịch bản lỗi, sau đó kiểm tra UI và đối chiếu bảng `SalesOrder`/`OrderItem` trong DB.
  - **Kết quả mong đợi:** Lỗi lưu DB rollback sạch không để lại đơn thiếu chi tiết; trên UI khóa nút tránh gửi lặp khi đang submit; khi nhận kết quả chưa xác định (`timeout`/`401`), giữ giỏ và thông báo rõ kiểm tra lịch sử đơn trước khi tạo lại.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ORD-10 — Tạo đơn bán hàng không tự động trừ số lượng tồn kho**
  - **Loại / Ưu tiên:** Thành công (Positive — quy tắc MVP) | Cao | **Liên kết:** `P04`, `FR-18`, `FR-23`
  - **Tiền điều kiện:** Đã ghi nhận ảnh chụp tồn kho các nguyên liệu tại `BF-DEMO-01` trước khi tạo đơn.
  - **Dữ liệu thử:** 1 đơn hợp lệ tạo bằng `demo.employee.a` tại `BF-DEMO-01`.
  - **Bước thực hiện:** (1) Ghi nhận số tồn tất cả nguyên liệu của `BF-DEMO-01`; (2) Tạo 1 đơn hợp lệ thành công; (3) Đọc lại số tồn của `BF-DEMO-01` và đối chiếu.
  - **Kết quả mong đợi:** Số tồn mọi nguyên liệu trước và sau khi tạo đơn giống hệt nhau; không phát sinh phiếu xuất kho tự động (khớp phạm vi MVP).
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

---

### Nhóm P05 — Báo sai đơn, sửa số lượng và hủy đơn (5 ca)

- **TC-ADJ-01 — Employee gửi báo sai đơn đã hoàn tất kèm lý do; không đổi trạng thái và doanh thu**
  - **Loại / Ưu tiên:** Thành công (Positive) | Cao | **Liên kết:** `P05`, `FR-19`, `FR-34`, `FR-38`
  - **Tiền điều kiện:** Có 1 đơn `COMPLETED` do `demo.employee.a` tạo tại `BF-DEMO-01` (ví dụ từ `TC-ORD-02`).
  - **Dữ liệu thử:** Lý do báo sai `SQA-CT-YYYYMMDD: Nhap nham so luong ly`.
  - **Bước thực hiện:** (1) Ghi nhận trạng thái đơn và doanh thu `BF-DEMO-01` trước báo sai; (2) Employee gửi báo sai kèm lý do; (3) Kiểm tra lại trạng thái đơn, hàng chờ Admin và doanh thu.
  - **Kết quả mong đợi:** Báo cáo sai được lưu và xuất hiện trong hàng chờ của `demo.branchadmin.01`; trạng thái đơn vẫn giữ `COMPLETED` và doanh thu chưa thay đổi.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ADJ-02 — Chặn gửi trùng báo sai đang chờ, thiếu lý do hoặc báo sai đơn đã hủy**
  - **Loại / Ưu tiên:** Sai dữ liệu (Negative) | Cao | **Liên kết:** `P05`, `FR-19`, `FR-34`
  - **Tiền điều kiện:** Đơn ở `TC-ADJ-01` đang có 1 báo cáo chờ xử lý; và có 1 đơn trạng thái `CANCELLED`.
  - **Dữ liệu thử:** (a) Gửi báo sai lần 2 cho đơn đang có báo cáo chờ; (b) Gửi báo sai với lý do rỗng/khoảng trắng; (c) Gửi báo sai cho đơn đã `CANCELLED`.
  - **Bước thực hiện:** Gửi lần lượt 3 trường hợp bằng `demo.employee.a`.
  - **Kết quả mong đợi:** Cả 3 trường hợp đều bị từ chối (`400`/`409`), không tạo báo cáo thứ 2 cho cùng 1 đơn.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ADJ-03 — Admin Chi nhánh sửa số lượng ly có lý do; lưu lịch sử và cập nhật tổng tiền**
  - **Loại / Ưu tiên:** Thành công (Positive) | Cao | **Liên kết:** `P05`, `FR-20`, `FR-35`, `FR-38`
  - **Tiền điều kiện:** Đăng nhập `demo.branchadmin.01`; đơn từ `TC-ADJ-01` đang ở hàng chờ báo sai (ví dụ 1 ly `30.000đ`).
  - **Dữ liệu thử:** Sửa số lượng dòng món từ `1` lên `2` ly; lý do `SQA-CT-YYYYMMDD: Sua dung 2 ly`.
  - **Bước thực hiện:** (1) Mở chi tiết đơn trong hàng chờ; (2) Nhập số lượng mới và lý do, bấm xác nhận sửa; (3) Kiểm tra tổng tiền đơn, lịch sử điều chỉnh (`OrderAdjustment`) và hàng chờ.
  - **Kết quả mong đợi:** Tổng tiền cập nhật chính xác theo đơn giá/size/topping đã lưu (`2 × đơn giá ly`); bản ghi lịch sử lưu đủ người sửa, thời điểm, lý do; báo cáo rời hàng chờ nhưng lý do gần nhất vẫn xem được.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ADJ-04 — Admin Chi nhánh hủy đơn có lý do; đơn không thể mở lại**
  - **Loại / Ưu tiên:** Thành công (Positive) | Cao | **Liên kết:** `P05`, `FR-20`, `FR-35`, `FR-38`
  - **Tiền điều kiện:** Đăng nhập `demo.branchadmin.01`; có đơn thử `COMPLETED` thuộc `BF-DEMO-01`.
  - **Dữ liệu thử:** Lý do hủy `SQA-CT-YYYYMMDD: Huy don thu nghiem`.
  - **Bước thực hiện:** (1) Hủy đơn kèm lý do; (2) Kiểm tra trạng thái đơn và lịch sử; (3) Đăng nhập `demo.employee.a` kiểm tra đơn trong `/orders/mine` hiển thị đúng trạng thái Đã hủy.
  - **Kết quả mong đợi:** Trạng thái đơn chuyển thành `CANCELLED`, lưu lý do/lịch sử; không có chức năng mở lại đơn đã hủy; Employee thấy trạng thái đã hủy chính xác.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ADJ-05 — Chặn sửa/hủy khi thiếu lý do, trên đơn đã hủy hoặc ngoài chi nhánh quản lý**
  - **Loại / Ưu tiên:** Sai dữ liệu & Trái quyền (Negative/Security) | Cao | **Liên kết:** `P05`, `FR-20`, `FR-35`, `NFR-02`
  - **Tiền điều kiện:** Đăng nhập `demo.branchadmin.01` (`BF-DEMO-01`).
  - **Dữ liệu thử:** (a) Sửa/hủy đơn hợp lệ nhưng bỏ trống lý do; (b) Sửa hoặc hủy lại đơn đã `CANCELLED`; (c) Gọi API sửa/hủy một đơn thuộc `BF-DEMO-02`.
  - **Bước thực hiện:** Gửi lần lượt 3 yêu cầu qua UI/API.
  - **Kết quả mong đợi:** (a) bị chặn `400`; (b) bị chặn `400`/`409` (đơn hủy không mở lại/sửa lại); (c) bị chặn `403 Forbidden`.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

---

### Nhóm P06 — Quản lý kho nhập/xuất thủ công và toàn vẹn tồn kho (5 ca)

- **TC-STK-01 — Ca tích hợp kho cơ bản: nhập, xuất, chặn vượt tồn và xung đột đồng thời** *(tham chiếu bài tập kho — đếm 1 ca tích hợp)*
  - **Loại / Ưu tiên:** Tích hợp (Integration) | Cao | **Liên kết:** `P06`, `FR-22`, `FR-23`, `NFR-05`, `NFR-08`
  - **Tiền điều kiện:** Môi trường local `BranchFlow_Test` đúng commit SHA xác nhận, đã seed nguyên liệu và tồn ban đầu.
  - **Dữ liệu thử:** Bộ fixture tích hợp kho (`StockTransactionIntegrationTests`): nhập hợp lệ, xuất hợp lệ, xuất vượt tồn, kiểm tra phiên bản cũ và 2 giao dịch xuất đồng thời.
  - **Bước thực hiện:** Chạy kiểm thử tích hợp kho trên `BranchFlow_Test`, lưu tệp `.trx`/log và đối chiếu `BranchIngredient` + `StockTransaction`.
  - **Kết quả mong đợi:** Nhập/xuất hợp lệ cập nhật số tồn và lưu lịch sử trong cùng giao dịch; xuất vượt tồn hoặc xung đột đồng thời bị chặn; tồn kho không bao giờ âm. *(Quy ước: đếm đúng 1 test case tích hợp, không tách thành 5 Pass riêng).*
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ đối chiếu lại commit/môi trường tại T07).

- **TC-STK-02 — Nhập kho thủ công đúng quyền và quản lý danh mục kho theo chi nhánh**
  - **Loại / Ưu tiên:** Thành công (Positive) | Cao | **Liên kết:** `P06`, `FR-21`, `FR-22`
  - **Tiền điều kiện:** Đăng nhập `demo.branchadmin.01` tại `BF-DEMO-01`; ghi nhận số tồn ban đầu $Q_0$ của 1 nguyên liệu thuộc danh mục kho chi nhánh.
  - **Dữ liệu thử:** Nhập thủ công `+2` đơn vị với ghi chú `SQA-CT-YYYYMMDD: Nhap thu nghiem`.
  - **Bước thực hiện:** (1) Mở màn hình quản lý kho `BF-DEMO-01`; (2) Tạo phiếu nhập `+2`; (3) Tải lại trang và kiểm tra tồn mới + lịch sử giao dịch.
  - **Kết quả mong đợi:** Số tồn tăng đúng thành $Q_0 + 2$; bản ghi giao dịch lưu đúng loại nhập, số lượng, `QuantityAfter`, chi nhánh `BF-DEMO-01` và người thực hiện.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-STK-03 — Xuất kho số lượng không hợp lệ hoặc vượt tồn bị chặn, không phát sinh tồn âm**
  - **Loại / Ưu tiên:** Giá trị biên & Sai dữ liệu (Boundary/Negative) | Cao | **Liên kết:** `P06`, `FR-23`, `NFR-08`
  - **Tiền điều kiện:** Nguyên liệu thử tại `BF-DEMO-01` có tồn hiện tại là $Q > 0$.
  - **Dữ liệu thử:** (a) Xuất `quantity = 0`; (b) Xuất `quantity = -1`; (c) Xuất `quantity = Q + 1` (vượt tồn).
  - **Bước thực hiện:** Gửi lần lượt 3 yêu cầu xuất kho qua UI/API bằng `demo.branchadmin.01`.
  - **Kết quả mong đợi:** Cả 3 đều bị từ chối `400`/`409`, thông báo lỗi rõ ràng; số tồn giữ nguyên là $Q$ (không âm) và không sinh bản ghi `StockTransaction` lỗi.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-STK-04 — Phân quyền xem và thao tác kho theo 4 vai trò và chi nhánh**
  - **Loại / Ưu tiên:** Trái quyền (Security) | Cao | **Liên kết:** `P06`, `FR-22`, `FR-25`, `NFR-02`
  - **Tiền điều kiện:** Đăng nhập lần lượt `demo.owner`, `demo.branchadmin.01` và `demo.employee.a`.
  - **Dữ liệu thử:** (a) Owner xem tồn 3 chi nhánh và thử gửi request nhập/xuất; (b) `demo.branchadmin.01` thử nhập/xuất kho `BF-DEMO-02`; (c) `demo.employee.a` không được cấp quyền kho thử gọi nhập/xuất.
  - **Bước thực hiện:** Kiểm tra hiển thị UI và gửi trực tiếp API kho cho cả 3 kịch bản.
  - **Kết quả mong đợi:** Owner chỉ đọc toàn chuỗi và bị chặn `403` khi ghi; Admin Chi nhánh bị chặn `403` ngoài chi nhánh; Employee không có quyền kho bị chặn `403`.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-STK-05 — Xuất kho đúng bằng số tồn hiện tại (giá trị biên tồn về 0)**
  - **Loại / Ưu tiên:** Giá trị biên (Boundary) | Trung bình | **Liên kết:** `P06`, `FR-23`, `NFR-08`
  - **Tiền điều kiện:** Trên môi trường `BranchFlow_Test` local, 1 nguyên liệu thử có tồn hiện tại là $Q > 0$ (ví dụ `2`).
  - **Dữ liệu thử:** Phiếu xuất thủ công với `quantity = Q` (ghi chú `SQA-CT-YYYYMMDD: Xuat bien ve 0`).
  - **Bước thực hiện:** (1) Tạo phiếu xuất đúng bằng $Q$; (2) Kiểm tra số tồn mới và lịch sử giao dịch; (3) Thử xuất thêm `1` khi tồn đang là `0`.
  - **Kết quả mong đợi:** Phiếu xuất đúng bằng $Q$ thành công, tồn về đúng `0` và lưu lịch sử; lượt xuất thêm `1` tiếp theo bị chặn vì vượt tồn.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

---

### Nhóm P07 — Báo cáo và đối chiếu Doanh thu (4 ca)

- **TC-REV-01 — Owner xem doanh thu toàn chuỗi và lọc theo từng chi nhánh**
  - **Loại / Ưu tiên:** Thành công (Positive) | Cao | **Liên kết:** `P07`, `FR-26`, `FR-27`, `FR-38`
  - **Tiền điều kiện:** Đăng nhập `demo.owner`; có dữ liệu đơn `COMPLETED` và `CANCELLED` ở tối thiểu 2 chi nhánh trong ngày kiểm thử.
  - **Dữ liệu thử:** Lọc khoảng ngày chứa ngày hiện tại (theo giờ VN) ở chế độ Toàn chuỗi, rồi lọc riêng `BF-DEMO-01` và `BF-DEMO-02`.
  - **Bước thực hiện:** (1) Mở màn hình Doanh thu; (2) Ghi nhận số đơn và tổng doanh thu toàn chuỗi và từng chi nhánh; (3) Đối chiếu với API/CSDL.
  - **Kết quả mong đợi:** Tổng doanh thu toàn chuỗi bằng tổng các chi nhánh; mỗi chi nhánh chỉ tính các đơn `COMPLETED` của đúng chi nhánh đó, loại trừ hoàn toàn đơn `CANCELLED`.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-REV-02 — Admin Chi nhánh xem doanh thu đúng phạm vi, chặn truy cập chi nhánh ngoài quyền**
  - **Loại / Ưu tiên:** Thành công & Trái quyền (Positive/Security) | Cao | **Liên kết:** `P07`, `FR-28`, `NFR-02`
  - **Tiền điều kiện:** Đăng nhập `demo.branchadmin.01` (`BF-DEMO-01`).
  - **Dữ liệu thử:** Bộ lọc ngày hiện tại trên `BF-DEMO-01` và thử truyền `branchId = 2` trực tiếp vào API doanh thu.
  - **Bước thực hiện:** (1) Xem doanh thu `BF-DEMO-01` trên UI và đối chiếu với số liệu `BF-DEMO-01` ở tài khoản Owner; (2) Gọi API doanh thu với `branchId = 2`.
  - **Kết quả mong đợi:** Số liệu `BF-DEMO-01` khớp 100% với Owner; yêu cầu đọc doanh thu `BF-DEMO-02` bị từ chối `403 Forbidden`.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-REV-03 — Đối chiếu doanh thu qua trọn vòng đời đơn (Tạo -> Báo sai -> Sửa -> Hủy)**
  - **Loại / Ưu tiên:** Thành công (Positive — E2E nghiệp vụ) | Cao | **Liên kết:** `P07`, `FR-26`, `FR-38`
  - **Tiền điều kiện:** Ghi nhận doanh thu ban đầu $R_0$ của `BF-DEMO-01` trong ngày kiểm thử.
  - **Dữ liệu thử:** Đơn giả lập 1 ly giá $P$ (từ `TC-ORD-02` $\rightarrow$ `TC-ADJ-01` $\rightarrow$ `TC-ADJ-03` sửa lên 2 ly $\rightarrow$ `TC-ADJ-04` hủy đơn).
  - **Bước thực hiện:** Đọc lại doanh thu `BF-DEMO-01` sau từng mốc: (1) Sau tạo 1 ly; (2) Sau gửi báo sai; (3) Sau Admin sửa thành 2 ly; (4) Sau Admin hủy đơn.
  - **Kết quả mong đợi:** Doanh thu lần lượt bằng: (1) $R_0 + P$; (2) vẫn là $R_0 + P$ (báo sai không đổi doanh thu); (3) $R_0 + 2P$; (4) quay đúng về $R_0$.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-REV-04 — Kiểm tra ranh giới ngày Việt Nam (UTC+7), dữ liệu rỗng và trạng thái lỗi tải**
  - **Loại / Ưu tiên:** Giá trị biên (Boundary) | Trung bình | **Liên kết:** `P07`, `FR-38`
  - **Tiền điều kiện:** (a) Trên `BranchFlow_Test` local, có fixture 2 đơn tạo lúc `23:55` (16:55 UTC) ngày $D$ và `00:05` (17:05 UTC) ngày $D+1$ theo giờ VN; (b) Lọc ngày không có đơn; (c) Giả lập API doanh thu lỗi/ngắt mạng.
  - **Dữ liệu thử:** Khoảng ngày `[D, D]`, `[D+1, D+1]`, 1 ngày tương lai không có đơn, và lỗi kết nối API.
  - **Bước thực hiện:** Lọc từng khoảng ngày và đối chiếu tổng tiền; kiểm tra UI khi rỗng và khi API lỗi rồi phục hồi bấm Thử lại.
  - **Kết quả mong đợi:** Đơn `23:55` VN tính vào ngày $D$, đơn `00:05` VN tính vào ngày $D+1$; ngày không có đơn hiển thị trạng thái rỗng/0đ rõ ràng; khi lỗi mạng hiển thị thông báo lỗi và nút Thử lại phục hồi được.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

---

### Nhóm P08 — Quản lý chi nhánh, tài khoản và phân công nhân sự (3 ca)

- **TC-ORG-01 — Admin Tổng quản lý tài khoản Admin Chi nhánh và phân công phạm vi**
  - **Loại / Ưu tiên:** Thành công (Positive) | Cao | **Liên kết:** `P08`, `FR-33`
  - **Tiền điều kiện:** Đăng nhập `demo.systemadmin` trên môi trường local `BranchFlow_Test`.
  - **Dữ liệu thử:** Tạo/kích hoạt/vô hiệu hóa 1 tài khoản thử `sqa.branchadmin.tmp` và gán/thu hồi chi nhánh `BF-DEMO-02`.
  - **Bước thực hiện:** (1) Tạo tài khoản và gán chi nhánh; (2) Đăng nhập thử để xác nhận vào đúng phạm vi; (3) Vô hiệu hóa hoặc thu hồi chi nhánh rồi kiểm tra lại quyền truy cập.
  - **Kết quả mong đợi:** Tài khoản nhận quyền theo đúng phân công hiện hành; khi thu hồi/vô hiệu hóa thì không còn truy cập được dữ liệu chi nhánh đó.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ORG-02 — Quản lý hồ sơ Employee theo chi nhánh và ràng buộc phân công duy nhất**
  - **Loại / Ưu tiên:** Thành công & Biên (Positive/Boundary) | Cao | **Liên kết:** `P08`, `FR-07`, `NFR-08`
  - **Tiền điều kiện:** Đăng nhập `demo.branchadmin.01` (`BF-DEMO-01`) và kiểm tra trên `BranchFlow_Test`.
  - **Dữ liệu thử:** (a) Sửa thông tin hồ sơ Employee thuộc `BF-DEMO-01`; (b) Thử gán thêm phân công chi nhánh hiệu lực thứ 2 cho 1 Employee đang có phân công hiệu lực (hoặc gán quản lý thứ 2 cho cùng chi nhánh).
  - **Bước thực hiện:** Thực hiện sửa hồ sơ trong phạm vi và kiểm tra ràng buộc phân công ở API/CSDL.
  - **Kết quả mong đợi:** Sửa hồ sơ Employee trong `BF-DEMO-01` thành công; hệ thống ngăn không để một Employee có 2 phân công chi nhánh đang hiệu lực cùng lúc và mỗi chi nhánh có tối đa 1 quản lý hiệu lực.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-ORG-03 — Cập nhật thông tin hồ sơ chi nhánh trong phạm vi (chờ xác nhận Q-02)**
  - **Loại / Ưu tiên:** Làm rõ theo MVP (Clarification) | Trung bình | **Liên kết:** `P08`, `FR-06`
  - **Tiền điều kiện:** Nhóm trưởng/BA xác nhận danh sách trường được phép sửa theo câu hỏi `Q-02` trong `T02`.
  - **Dữ liệu thử:** Cập nhật thuộc tính được cho phép trên chi nhánh trong phạm vi và thử sửa chi nhánh ngoài phạm vi.
  - **Bước thực hiện:** Thực hiện cập nhật các trường đã xác nhận qua UI/API; kiểm tra dữ liệu lưu và từ chối ngoài phạm vi.
  - **Kết quả mong đợi:** Cập nhật đúng các trường được phép trong phạm vi; chặn sửa ngoài phạm vi (`403`). *(Ghi chú: nếu `Q-02` chưa chốt hoặc tính năng chưa mở ở bản deploy, ghi nhận `Blocked` tại T07 kèm lý do cụ thể).*
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ xác nhận `Q-02` và chạy tại T07).

---

### Nhóm NFR — Responsive, tương thích trình duyệt, khả năng sử dụng và hiệu năng (4 ca)

- **TC-NFR-01 — Kiểm tra giao diện Responsive ở 360px, 768px và 1366px**
  - **Loại / Ưu tiên:** Phi chức năng (Bắt buộc) | Cao | **Liên kết:** `NFR-04`
  - **Tiền điều kiện:** Ứng dụng Web đang chạy trên môi trường xác nhận.
  - **Dữ liệu thử:** 3 kích thước viewport `360×800`, `768×1024`, `1366×768` trên các màn hình: Đăng nhập, Menu/Tạo đơn, Lịch sử đơn, Kho, Doanh thu, Hồ sơ nhân viên.
  - **Bước thực hiện:** Mở từng màn hình ở cả 3 viewport, kiểm tra cuộn ngang ngoài ý muốn, chồng chéo nút bấm, khả năng bấm thao tác chính và chụp ảnh minh chứng kèm thông số trình duyệt.
  - **Kết quả mong đợi:** Tất cả luồng chính thao tác được ở cả 3 mức màn hình; không vỡ bố cục, không tràn ngang trang ngoài bảng dữ liệu cuộn cục bộ có chủ đích.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-NFR-02 — Kiểm tra tương thích trình duyệt (Chrome, Edge và Chrome Android)**
  - **Loại / Ưu tiên:** Phi chức năng (Nên có) | Trung bình | **Liên kết:** `NFR-07`
  - **Tiền điều kiện:** Xác định rõ phiên bản trình duyệt, hệ điều hành và thiết bị (ghi rõ thiết bị Android thật hay giả lập theo `Q-06`).
  - **Dữ liệu thử:** Luồng cơ bản Đăng nhập $\rightarrow$ Xem menu $\rightarrow$ Tạo đơn $\rightarrow$ Xem doanh thu.
  - **Bước thực hiện:** Thực hiện luồng cơ bản trên từng trình duyệt mục tiêu, ghi phiên bản trình duyệt/OS và kết quả từng bước.
  - **Kết quả mong đợi:** Các luồng chính hiển thị và vận hành nhất quán trên Chrome, Edge và Chrome Android; nếu thiếu thiết bị Android thật thì ghi rõ giới hạn giả lập, không khẳng định đã kiểm trên máy thật.
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ T07).

- **TC-NFR-03 — Đánh giá khả năng sử dụng: 3 người thử tạo đơn 1 món trong tối đa 2 phút**
  - **Loại / Ưu tiên:** Phi chức năng (Nên có) | Trung bình | **Liên kết:** `NFR-06`
  - **Tiền điều kiện:** Nhóm thống nhất lịch và 3 người kiểm thử nội bộ (theo `Q-05` của T02) cùng tài liệu hướng dẫn ngắn.
  - **Dữ liệu thử:** Nhiệm vụ tạo 1 đơn gồm 1 món có chọn size và topping tại `BF-DEMO-01`.
  - **Bước thực hiện:** Hướng dẫn ngắn cho từng người thử, bấm giờ thực tế từ lúc mở màn hình đến khi tạo xong đơn, ghi nhận thời gian và các vướng mắc (nếu có).
  - **Kết quả mong đợi:** Cả 3 người hoàn thành trong <= 2 phút; ghi trung thực thời gian thực đo. *(Nếu chưa tổ chức được lượt thử 3 người, ghi rõ `Not Run`/`Blocked` tại T07).*
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ `Q-05` và T07).

- **TC-NFR-04 — Kiểm tra hiệu năng cơ bản với 10 người dùng đồng thời**
  - **Loại / Ưu tiên:** Phi chức năng (Nên có) | Trung bình | **Liên kết:** `NFR-03`
  - **Tiền điều kiện:** Môi trường có đủ điều kiện chạy tải 10 người dùng đồng thời trên dữ liệu demo (xác nhận theo `Q-04` của T02; kiểm tải mở rộng ngoài phạm vi).
  - **Dữ liệu thử:** Các thao tác đọc danh sách/menu/dashboard doanh thu cơ bản trong thời lượng xác định.
  - **Bước thực hiện:** Chạy kịch bản tải 10 người dùng đồng thời, ghi cấu hình máy, dữ liệu, thời lượng và xuất log/summary thời gian phản hồi p95.
  - **Kết quả mong đợi:** 95% yêu cầu danh sách/dashboard cơ bản phản hồi <= 3 giây. *(Nếu môi trường dùng chung không cho phép chạy tải, đánh `Blocked`/`Not Run` theo `Q-04`, không nới ngưỡng).*
  - **Trạng thái T05:** `Not Run` | **Thực tế / Minh chứng:** Chưa chạy (chờ `Q-04` và T07).

---

## 5. Chức năng hoãn ngoài phạm vi MVP (Không đưa vào mẫu số kiểm thử MVP)

Theo `T01` (Mục 3), `T02` (Mục 4.3) và `docs/mvp-scope.md`, các yêu cầu dưới đây thuộc **phần hoãn hoặc ngoài phạm vi đợt kiểm thử này**. Không thiết kế ca nghiệm thu MVP và không báo cáo là đã kiểm thử khi chưa có phiên bản triển khai và bằng chứng phù hợp:

| Mã FR gốc (T02) | Nội dung chức năng hoãn / ngoài phạm vi | Trạng thái trong T05 | Cách xử lý tại T07 |
|---|---|---|---|
| **FR-24** | Employee kiểm kê thực tế và lập phiếu kiểm kê | Hoãn khỏi MVP | Ngoài phạm vi (`Out of Scope` / không kiểm thử). |
| **FR-29–FR-32** | Nhập, sửa, xem và bảo vệ dữ liệu bảng lương | Hoãn khỏi MVP | Ngoài phạm vi (`Out of Scope` / không kiểm thử). |
| **FR-36** | Quy trình điều chuyển Employee giữa các chi nhánh | Hoãn khỏi MVP | Không kiểm thử luồng điều chuyển; chỉ kiểm tra ràng buộc 1 phân công hiệu lực ở `TC-ORG-02`. |
| **FR-37** | Admin phê duyệt / từ chối phiếu kiểm kê | Hoãn khỏi MVP | Ngoài phạm vi (`Out of Scope` / không kiểm thử). |
| **FR-39** | Tính thực lĩnh bảng lương | Hoãn khỏi MVP | Ngoài phạm vi (`Out of Scope` / không kiểm thử). |
| **Khác (T01)** | Báo sai nhiều bước, dashboard nâng cao, thanh toán trực tuyến, tích điểm, app di động native, tích hợp POS, kiểm tải mở rộng | Ngoài phạm vi | Không đưa vào phạm vi kiểm thử và kết luận chất lượng MVP. |

---

## 6. Ma trận truy vết Yêu cầu – Phạm vi – Test Case (RTM)

### 6.1. Truy vết 31 Yêu cầu chức năng trong phạm vi MVP (20 Giữ lại + 11 Làm rõ)

| Mã FR | Phân loại (T02) | Phạm vi (T01) | Các Test Case phủ yêu cầu | Trạng thái T05 |
|---|---|---|---|---|
| **FR-01** | Giữ lại | P01 | `TC-AUTH-01`, `TC-AUTH-02`, `TC-AUTH-03`, `TC-RBAC-05` | `Not Run` |
| **FR-02** | Giữ lại | P02 | `TC-RBAC-01`, `TC-RBAC-02`, `TC-RBAC-04`, `TC-RBAC-06`, `TC-MENU-05` | `Not Run` |
| **FR-03** | Giữ lại | P02 | `TC-RBAC-01`, `TC-RBAC-02`, `TC-RBAC-03`, `TC-RBAC-06` | `Not Run` |
| **FR-04** | Giữ lại | P01 | `TC-AUTH-04` | `Not Run` |
| **FR-05** | Giữ lại | P02 | `TC-RBAC-03` | `Not Run` |
| **FR-06** | Làm rõ MVP | P08 | `TC-ORG-03` *(chờ xác nhận trường sửa theo Q-02)* | `Not Run` |
| **FR-07** | Làm rõ MVP | P08 | `TC-AUTH-03`, `TC-ORG-02` | `Not Run` |
| **FR-08** | Giữ lại | P02 | `TC-RBAC-01` | `Not Run` |
| **FR-09** | Giữ lại | P03 | `TC-MENU-01`, `TC-MENU-02`, `TC-MENU-05` | `Not Run` |
| **FR-10** | Giữ lại | P03 | `TC-MENU-01` | `Not Run` |
| **FR-11** | Giữ lại | P03 | `TC-MENU-01` | `Not Run` |
| **FR-12** | Giữ lại | P03 | `TC-MENU-03`, `TC-MENU-05`, `TC-ORD-06` | `Not Run` |
| **FR-13** | Giữ lại | P03 | `TC-MENU-04` | `Not Run` |
| **FR-14** | Giữ lại | P04 | `TC-RBAC-02`, `TC-ORD-02` | `Not Run` |
| **FR-15** | Giữ lại | P04 | `TC-ORD-01`, `TC-ORD-03` | `Not Run` |
| **FR-16** | Làm rõ MVP | P04 | `TC-ORD-02`, `TC-ORD-04`, `TC-ORD-05`, `TC-ORD-07` | `Not Run` |
| **FR-17** | Giữ lại | P04 | `TC-ORD-01` | `Not Run` |
| **FR-18** | Giữ lại | P04 | `TC-ORD-02`, `TC-ORD-03`, `TC-ORD-05`, `TC-ORD-06`, `TC-ORD-09`, `TC-ORD-10` | `Not Run` |
| **FR-19** | Làm rõ MVP | P04, P05 | `TC-ORD-08`, `TC-ADJ-01`, `TC-ADJ-02` | `Not Run` |
| **FR-20** | Làm rõ MVP | P05 | `TC-ADJ-03`, `TC-ADJ-04`, `TC-ADJ-05` | `Not Run` |
| **FR-21** | Làm rõ MVP | P06 | `TC-STK-02` | `Not Run` |
| **FR-22** | Giữ lại | P06 | `TC-STK-01`, `TC-STK-02`, `TC-STK-04` | `Not Run` |
| **FR-23** | Giữ lại | P06 | `TC-ORD-10`, `TC-STK-01`, `TC-STK-03`, `TC-STK-05` | `Not Run` |
| **FR-25** | Làm rõ MVP | P06 | `TC-STK-04` | `Not Run` |
| **FR-26** | Làm rõ MVP | P07 | `TC-REV-01`, `TC-REV-03` | `Not Run` |
| **FR-27** | Giữ lại | P07 | `TC-REV-01` | `Not Run` |
| **FR-28** | Giữ lại | P07 | `TC-REV-02` | `Not Run` |
| **FR-33** | Giữ lại | P08 | `TC-AUTH-03`, `TC-ORG-01` | `Not Run` |
| **FR-34** | Làm rõ MVP | P05 | `TC-ADJ-01`, `TC-ADJ-02` | `Not Run` |
| **FR-35** | Làm rõ MVP | P05 | `TC-ADJ-03`, `TC-ADJ-04`, `TC-ADJ-05` | `Not Run` |
| **FR-38** | Làm rõ MVP | P07 | `TC-ADJ-01`, `TC-ADJ-03`, `TC-ADJ-04`, `TC-REV-01`, `TC-REV-03`, `TC-REV-04` | `Not Run` |

### 6.2. Truy vết 8 Yêu cầu phi chức năng (NFR-01–NFR-08)

| Mã NFR | Mức ưu tiên (T02) | Các Test Case phủ yêu cầu | Ghi chú điều kiện chạy |
|---|---|---|---|
| **NFR-01** | Bắt buộc | `TC-AUTH-02`, `TC-AUTH-05` | Kiểm tra CSDL thử và response đã khử bí mật. |
| **NFR-02** | Bắt buộc | `TC-RBAC-01`–`05`, `TC-MENU-05`, `TC-ORD-08`, `TC-ADJ-05`, `TC-STK-04`, `TC-REV-02` | Kiểm tra trực tiếp cả UI và API server. |
| **NFR-03** | Nên có | `TC-NFR-04` | Phụ thuộc xác nhận điều kiện chạy tải 10 CCU (`Q-04`). |
| **NFR-04** | Bắt buộc | `TC-NFR-01` | Kiểm tra ở 360px, 768px, 1366px có ảnh minh chứng. |
| **NFR-05** | Bắt buộc | `TC-ORD-09`, `TC-STK-01` | Đối chiếu trước/sau giao dịch khi có lỗi/xung đột. |
| **NFR-06** | Nên có | `TC-NFR-03` | Phụ thuộc lịch 3 người thử nội bộ (`Q-05`). |
| **NFR-07** | Nên có | `TC-NFR-02` | Ghi rõ phiên bản trình duyệt & thiết bị thật/giả lập (`Q-06`). |
| **NFR-08** | Bắt buộc | `TC-STK-01`, `TC-STK-03`, `TC-STK-05`, `TC-ORG-02` | Không tồn âm, không trùng phân công chi nhánh hiệu lực. |

---

## 7. Điểm cần nhóm xác nhận trước khi chốt baseline và chạy T07

1. **Chốt baseline `T02` (`Q-01`, `Q-02`):** `T02` hiện ở bản nháp `v0.1`; cần nhóm trưởng xác nhận phân loại 31 FR MVP / 8 FR hoãn và danh sách trường được sửa của `FR-06` (`TC-ORG-03`).
2. **Xác nhận phiên bản triển khai (`Q-03` / T06):** Trước khi chạy `T07`, cần chốt commit SHA trên local `BranchFlow_Test` và xác nhận SHA binary đang chạy trên Azure demo (`branchflow-team-web-khang153.azurewebsites.net`).
3. **Xác nhận điều kiện cho các ca `NFR` nên có (`Q-04`, `Q-05`, `Q-06`):** Nếu chưa có môi trường chạy tải 10 CCU (`TC-NFR-04`), lịch 3 người thử Usability (`TC-NFR-03`) hoặc thiết bị Android thật (`TC-NFR-02`), sẽ ghi rõ trạng thái `Blocked`/`Not Run` hoặc giới hạn giả lập tại `T07`.
4. **Dữ liệu món tạm ngưng và nguyên liệu thử trên demo (`T06`):** Các ca có tác động ghi cấu trúc (`TC-AUTH-03`, `TC-MENU-01`–`03`, `TC-ORD-06`, `TC-STK-01`, `TC-STK-05`, `TC-REV-04`, `TC-ORG-01`–`02`) sẽ ưu tiên thực thi trên `BranchFlow_Test` local để bảo toàn dữ liệu demo dùng chung.
