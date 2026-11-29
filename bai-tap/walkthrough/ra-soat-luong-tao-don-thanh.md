# Ghi nhận rà soát yêu cầu và mã luồng tạo đơn (Chuẩn bị Walkthrough — BT06)

## 1. Thông tin rà soát

- **Nhiệm vụ:** BT06 — Rà soát yêu cầu và mã luồng tạo đơn (Bài tập 2: Walkthrough, Nhóm 7).
- **Người rà soát (Reviewer):** Nguyễn Công Thành.
- **Ngày rà soát chuẩn bị:** 20/11/2026 (cập nhật bố cục tài liệu theo góp ý review ngày 23/11/2026 vào ngày 29/11/2026).
- **Phiên Walkthrough dự kiến:** 08:00 ngày 17/12/2026 (trực tuyến; chưa xác nhận nền tảng và liên kết họp).
- **Phiên bản mã đối chiếu:** Mã nguồn BranchFlow nhánh `main`, phiên bản tham chiếu `8f56909e3088f2d9712ef65f5ddaab11275d64ea` (cần đối chiếu lại trước phiên ngày 17/12/2026).
- **Trạng thái tài liệu:** **Quan sát độc lập chuẩn bị trước phiên** — chưa phải kết luận tập thể, chưa phải biên bản Walkthrough và chưa phải bằng chứng kiểm thử runtime.

> **Lưu ý nguyên tắc:**
> - Tài liệu này chỉ ghi nhận các đối chiếu từ việc đọc tài liệu yêu cầu và mã nguồn tĩnh ở phiên bản tham chiếu.
> - Mọi điểm nghi vấn được đánh dấu là **Nhận định độc lập / Cần làm rõ trong phiên**, **không coi là lỗi hay kết luận của nhóm** khi chưa có thảo luận thống nhất và/hoặc minh chứng kiểm thử thực tế.
> - Toàn bộ 18 mục trong `checklist-walkthrough.md` vẫn giữ nguyên trạng thái `Chờ rà soát` cho đến khi phiên Walkthrough thực tế diễn ra.

---

## 2. Phạm vi tài liệu và mã nguồn đã đọc

| Thành phần | Vị trí đối chiếu | Nội dung rà soát |
|---|---|---|
| Phạm vi MVP | `docs/mvp-scope.md` (dòng 1–18) | Quyền Employee, quy tắc giá lấy từ CSDL, giới hạn tối đa 3 phần/topping/ly, ngày Việt Nam và các chức năng hoãn. |
| Kế hoạch & Checklist | `ke-hoach-walkthrough.md`; `checklist-walkthrough.md` | 3 tình huống Walkthrough và 18 tiêu chí đối chiếu `W01–W18`. |
| API Controller | `OrdersController.cs` (dòng 8–28) | Phân quyền `EMPLOYEE`, lấy `UserId`, gọi `IOrderService.CreateAsync`, ánh xạ ngoại lệ sang mã HTTP. |
| Hợp đồng dữ liệu (DTO) | `Contracts.cs` (dòng 16–34) | Cấu trúc `CreateOrderRequest`, `CreateOrderItem`, `CreateOrderTopping`, `CreatedOrder` và `JsonUnmappedMemberHandling.Disallow`. |
| Dịch vụ menu & quyền | `OrderMenuService.cs` (dòng 17–40) | Kiểm tra `branchId > 0`, kiểm tra `HasBranchScopeAsync`, trả `null` khi chi nhánh/menu không khả dụng. |
| Dịch vụ tạo đơn | `OrderService.cs` (dòng 9–128) | Hàm `PriceItems` (dòng 13–74) và `CreateAsync` (dòng 77–128): kiểm tra đầu vào, tính giá, snapshot, cấp mã, giao dịch và rollback. |
| Repository tạo đơn | `OrderRepository.cs` (dòng 11–20) | Cấp mã đơn qua thủ tục `dbo.usp_GetNextOrderCode` trong giao dịch hiện hành. |
| Mã test tham chiếu | `OrderPricingTests.cs` (dòng 1–41); `OrderServiceTests.cs` (dòng 1–200) | Tham chiếu các kịch bản đã được viết trong mã test; **không coi là kết quả chạy kiểm thử** cho phiên này. |

---

## 3. Đối chiếu chi tiết theo 18 tiêu chí Checklist (`W01–W18`)

*(Ghi chú: Toàn bộ nhận định dưới đây là ghi nhận đọc mã độc lập của Người rà soát chuẩn bị trước phiên, không thay thế quyết định tập thể. Trạng thái chính thức trên `checklist-walkthrough.md` vẫn là `Chờ rà soát` cho đến khi phiên họp diễn ra.)*

### Nhóm A — Phạm vi, phân quyền và hợp đồng đầu vào (`W01–W07`)

- **W01 — Phạm vi, mục tiêu và phiên bản mã đã được xác nhận trước phiên?**
  - **Vị trí đối chiếu:** `docs/mvp-scope.md`; kế hoạch Walkthrough Mục 3.
  - **Ghi nhận đọc mã độc lập:** Đã đối chiếu đúng phiên bản `8f56909e3088f2d9712ef65f5ddaab11275d64ea`. Cần xác minh lại trước phiên 17/12/2026 xem nhóm giữ nguyên mốc này hay cập nhật phiên bản mới hơn.
  - **Nhận định chuẩn bị:** Cần xác nhận trước phiên (liên kết `CH-01`).

- **W02 — Endpoint tạo đơn chỉ cho vai trò được xác định trong yêu cầu?**
  - **Vị trí đối chiếu:** `OrdersController.cs:8–17`.
  - **Ghi nhận đọc mã độc lập:** Controller gắn `[Authorize(Roles = "EMPLOYEE")]` (dòng 10) cho toàn bộ route `api/orders`, khớp với `docs/mvp-scope.md` (chỉ Employee tạo đơn).
  - **Nhận định chuẩn bị:** Phù hợp theo đọc mã; cần đối chiếu cấu hình ánh xạ claim vai trò (liên kết `CH-02`).

- **W03 — Danh tính người dùng được lấy và truyền xuống service nhất quán?**
  - **Vị trí đối chiếu:** `OrdersController.cs:13, 21`.
  - **Ghi nhận đọc mã độc lập:** Dòng 13 trích `UserId` bằng `int.Parse` trên `User.FindFirst("sub")!.Value` rồi truyền xuống `orders.CreateAsync` (dòng 21); chưa kiểm tra null hoặc dùng `int.TryParse`.
  - **Nhận định chuẩn bị:** Cần làm rõ (liên kết `QS-01`).

- **W04 — Request chỉ chứa dữ liệu được phép; dữ liệu giá do client gửi có được xử lý đúng contract?**
  - **Vị trí đối chiếu:** `Contracts.cs:26–31`; `OrderService.cs:12–13`.
  - **Ghi nhận đọc mã độc lập:** `CreateOrderRequest`, `CreateOrderItem`, `CreateOrderTopping` chỉ chứa ID và số lượng, không có trường giá; cả 3 DTO đều gắn thuộc tính `JsonUnmappedMemberHandling` (chế độ `Disallow`).
  - **Nhận định chuẩn bị:** Phù hợp theo đọc mã; cần xác minh thêm phòng thủ khi `request` là `null` ở tầng Application (liên kết `QS-02`).

- **W05 — Mã chi nhánh không hợp lệ bị từ chối trước khi xử lý?**
  - **Vị trí đối chiếu:** `OrderService.cs:77–82`.
  - **Ghi nhận đọc mã độc lập:** Dòng 79–80 kiểm tra `request.BranchId <= 0` và ném `OrderValidationException` trước khi mở giao dịch ở dòng 82 (`BeginTransactionAsync`).
  - **Nhận định chuẩn bị:** Phù hợp với `BranchId`; cần hỏi về việc kiểm tra sơ bộ danh sách `Items` trước khi mở giao dịch (liên kết `QS-03`).

- **W06 — Quyền chi nhánh được kiểm tra trước khi đọc menu và xử lý đơn?**
  - **Vị trí đối chiếu:** `OrderMenuService.cs:29–35`; `OrderService.cs:88–93`.
  - **Ghi nhận đọc mã độc lập:** `OrderService.CreateAsync` gọi `menus.GetMenuByBranchAsync` (dòng 89). Trong đó `OrderMenuService` gọi `_branchAccess.HasBranchScopeAsync(userId, branchId, ct)` (dòng 30) trước khi đọc `_orderMenuRepository` (dòng 33), ném `UnauthorizedAccessException` nếu ngoài phạm vi.
  - **Nhận định chuẩn bị:** Phù hợp theo đọc mã; cần đối chiếu điều kiện tài khoản/phân công còn hiệu lực trong `HasBranchScopeAsync` (liên kết `CH-03`).

- **W07 — Menu/chi nhánh không khả dụng được chuyển thành kết quả phù hợp?**
  - **Vị trí đối chiếu:** `OrderMenuService.cs:33–40`; `OrderService.cs:89–90, 118–122`; `OrdersController.cs:27`.
  - **Ghi nhận đọc mã độc lập:** Khi `menuData` là `null`, `OrderMenuService` trả `null`, `OrderService` ném `OrderBranchUnavailableException` (dòng 90) và Controller trả mã HTTP 404 (dòng 27). Nhánh `SqlException` mã `51001` (dòng 118) cũng rollback và chuyển về `OrderBranchUnavailableException`.
  - **Nhận định chuẩn bị:** Phù hợp theo đọc mã; cần đối chiếu điều kiện phát sinh mã `51001` trong SQL (liên kết `CH-04`).

### Nhóm B — Kiểm tra dữ liệu món, topping, ghi chú và tính giá (`W08–W12`)

- **W08 — Danh sách món, số dòng, số ly và mã size được kiểm tra?**
  - **Vị trí đối chiếu:** `OrderService.cs:15–26`.
  - **Ghi nhận đọc mã độc lập:** Kiểm tra `Items` có từ 1 đến 100 dòng (dòng 15); mỗi dòng có `Quantity` từ 1 đến 999 ly, `Toppings` và `NoteOptionIds` không null và không quá 100 phần tử (dòng 20); `ProductSizeId > 0` (dòng 22) và thuộc `menu.Categories` (dòng 24–26).
  - **Nhận định chuẩn bị:** Cần làm rõ ngưỡng kỹ thuật 100/999 và việc dùng `SingleOrDefault`/`Single` (liên kết `QS-04`).

- **W09 — Topping không trùng, không vượt số phần cho phép và thuộc menu?**
  - **Vị trí đối chiếu:** `OrderService.cs:30–44`.
  - **Ghi nhận đọc mã độc lập:** Dùng `HashSet<int> toppingIds` để chống trùng; kiểm tra `ToppingId > 0`, `Quantity` trong khoảng 1..3 (dòng 37), tồn tại trong `menu.ToppingGroups` (dòng 39–40) và không vượt `topping.MaxQuantity` (dòng 41). Khớp `docs/mvp-scope.md` (tối đa 3 phần/topping/ly).
  - **Nhận định chuẩn bị:** Phù hợp theo đọc mã; cần hỏi quy tắc ưu tiên khi `MaxQuantity > 3` trong CSDL (liên kết `CH-05`).

- **W10 — Lựa chọn ghi chú có được kiểm tra mã, nhóm và giới hạn?**
  - **Vị trí đối chiếu:** `OrderService.cs:46–55`; `Contracts.cs:23`.
  - **Ghi nhận đọc mã độc lập:** Kiểm tra `id > 0`, `group is null`, `group.MaxSelections < 1`, `!noteIds.Add(id)` và `!groups.Add(group.Id)`. Tuy nhiên, `!groups.Add(group.Id)` luôn khóa cứng tối đa **1 lựa chọn cho mỗi nhóm ghi chú**, không dùng giá trị `group.MaxSelections` khi lớn hơn 1.
  - **Nhận định chuẩn bị:** Cần làm rõ — nghi vấn lệch giữa thuộc tính `MaxSelections` và điều kiện kiểm tra trong mã (liên kết `QS-05`).

- **W11 — Giá, tên sản phẩm, size và topping được lấy từ menu và lưu snapshot?**
  - **Vị trí đối chiếu:** `OrderService.cs:24–44, 55`.
  - **Ghi nhận đọc mã độc lập:** `ProductNameSnapshot`, `SizeNameSnapshot`, `UnitPriceSnapshot`, `ToppingNameSnapshot`, `UnitPriceSnapshot` (topping) và `NoteNameSnapshot` đều lấy trực tiếp từ `menu` đọc từ CSDL, không tin dữ liệu từ client.
  - **Nhận định chuẩn bị:** Phù hợp theo đọc mã.

- **W12 — Tính tiền từng dòng, tổng tiền và trường hợp tràn/số vượt giới hạn có được xem xét?**
  - **Vị trí đối chiếu:** `OrderService.cs:42, 57, 60–72, 93–94`; `OrdersController.cs:24–25`.
  - **Ghi nhận đọc mã độc lập:** Có sử dụng `checked(...)` ở dòng 42, 57, 63, 94 và kiểm tra biên `0 <= total <= 9999999999999999.99m` ở dòng 69. Tuy nhiên phép tính ở dòng 42 và 57 nằm ngoài khối `try/catch (OverflowException)` (dòng 62–67) nên trả về tiêu đề/chi tiết phản hồi 400 khác với tràn số ở dòng 63; ngoài ra dòng 94 tính lại tổng tiền lần thứ hai.
  - **Nhận định chuẩn bị:** Cần làm rõ về tính nhất quán phản hồi tràn số (liên kết `QS-06`).

### Nhóm C — Ngày nghiệp vụ, cấp mã, giao dịch và xử lý ngoại lệ (`W13–W17`)

- **W13 — Ngày nghiệp vụ và trạng thái đơn khớp yêu cầu đã xác nhận?**
  - **Vị trí đối chiếu:** `OrderService.cs:85–86, 99–109`; `docs/mvp-scope.md`.
  - **Ghi nhận đọc mã độc lập:** `BusinessDate` tính theo UTC+7 (`TimeSpan.FromHours(7)`, dòng 86) khớp yêu cầu ngày Việt Nam; `CreatedAt` lưu UTC (dòng 106); `Status` gán `"COMPLETED"` ngay khi tạo (dòng 107).
  - **Nhận định chuẩn bị:** Phù hợp theo đọc mã; cần xác nhận lại trạng thái khởi tạo trong phiên (liên kết `CH-06`).

- **W14 — Mã đơn được cấp sau khi xác nhận quyền, menu và dữ liệu hợp lệ?**
  - **Vị trí đối chiếu:** `OrderService.cs:88–97`.
  - **Ghi nhận đọc mã độc lập:** Thứ tự gọi trong `CreateAsync`: `GetMenuByBranchAsync` (dòng 89) -> `PriceItems` (dòng 93) -> `orders.AllocateCodeAsync` (dòng 97). Nếu quyền, menu hoặc dữ liệu không hợp lệ thì không cấp mã.
  - **Nhận định chuẩn bị:** Phù hợp theo đọc mã.

- **W15 — Header, dòng món và snapshot được lưu trong giao dịch; có nhánh rollback khi lỗi?**
  - **Vị trí đối chiếu:** `OrderService.cs:82–84, 99–126`; `OrderRepository.cs:11–20`.
  - **Ghi nhận đọc mã độc lập:** Cấp mã, thêm `SalesOrder` cùng `OrderItems` và lưu thay đổi đều nằm giữa `BeginTransactionAsync` (dòng 82) và `CommitTransactionAsync` (dòng 114). Cả hai khối `catch` (dòng 118 và 123) đều gọi `RollbackTransactionAsync(CancellationToken.None)`.
  - **Nhận định chuẩn bị:** Phù hợp cơ bản; cần làm rõ phạm vi mở giao dịch sớm và hành vi khi rollback phát sinh lỗi (liên kết `QS-07`).

- **W16 — Phản hồi API cho các ngoại lệ được đối chiếu với contract và yêu cầu?**
  - **Vị trí đối chiếu:** `OrdersController.cs:21–27`.
  - **Ghi nhận đọc mã độc lập:** Controller bắt 4 loại ngoại lệ: `OrderValidationException` (400), `OverflowException` (400), `UnauthorizedAccessException` (403) và `OrderBranchUnavailableException` (404). Các ngoại lệ khác (`DbUpdateException`, `SqlException` khác `51001`, `OperationCanceledException`) chuyển lên middleware mặc định.
  - **Nhận định chuẩn bị:** Cần làm rõ cơ chế xử lý lỗi toàn cục (liên kết `QS-08`).

- **W17 — Yêu cầu gửi lại khi phản hồi bị gián đoạn đã được làm rõ?**
  - **Vị trí đối chiếu:** `OrderService.cs:96–116`; `Contracts.cs:26–31`.
  - **Ghi nhận đọc mã độc lập:** `CreateOrderRequest` không có khóa idempotency (`ClientRequestId`/`IdempotencyKey`). Mỗi request `POST /api/orders` hợp lệ đều cấp mã mới và tạo đơn mới; nếu máy chủ đã commit nhưng mạng ngắt trước khi trình duyệt nhận 201 và người dùng gửi lại, API hiện không nhận diện đơn trùng.
  - **Nhận định chuẩn bị:** Câu hỏi trọng tâm cần nhóm thống nhất trong phiên; chưa kết luận là lỗi (liên kết `QS-09`).

### Nhóm D — Ghi nhận và theo dõi sau phiên (`W18`)

- **W18 — Mỗi vấn đề đã thống nhất có vị trí, mô tả, người theo dõi và bước tiếp theo?**
  - **Vị trí đối chiếu:** Biên bản và danh sách vấn đề của phiên Walkthrough.
  - **Ghi nhận đọc mã độc lập:** Phiên Walkthrough thực tế chưa diễn ra. Danh sách quan sát `QS-01`–`QS-09` ở Mục 4 được chuẩn bị sẵn vị trí và câu hỏi để Thư ký chuyển vào sổ vấn đề sau khi nhóm thống nhất.
  - **Nhận định chuẩn bị:** Chờ phiên thực tế.

---

## 4. Danh sách quan sát độc lập và nghi vấn cần thảo luận trong phiên

> Toàn bộ 9 mục `QS-01` đến `QS-09` dưới đây là **nhận định độc lập của Người rà soát (Nguyễn Công Thành)** nhằm phục vụ thảo luận tại phiên Walkthrough, **chưa phải lỗi đã xác nhận hay kết luận chung của nhóm**.

### 4.1. Bảng tóm tắt 9 quan sát độc lập

| Mã | Liên kết & vị trí mã (`8f56909`) | Tóm tắt quan sát độc lập (chưa kết luận lỗi) |
|---|---|---|
| **QS-01** | `W03` — `OrdersController.cs:13` | Trích `UserId` bằng `int.Parse(User.FindFirst("sub")!.Value)` không kiểm tra null/TryParse. |
| **QS-02** | `W04` — `Contracts.cs:26–31`; `OrderService.cs:15, 79` | Chưa kiểm tra `request is null` ở tầng Application (`CreateAsync`, `PriceItems`). |
| **QS-03** | `W05`, `W15` — `OrderService.cs:79–94` | Chỉ chặn `BranchId <= 0` trước `BeginTransactionAsync`; lỗi cấu trúc `Items` kiểm tra sau khi đã mở giao dịch và đọc menu. |
| **QS-04** | `W08` — `OrderService.cs:15–26` | Ngưỡng 100 dòng / 999 ly chưa thấy nêu trong `mvp-scope.md`; dùng `SingleOrDefault`/`Single` khi tra `ProductSizeId`. |
| **QS-05** | `W10` — `OrderService.cs:46–55`; `Contracts.cs:23` | Khóa cứng tối đa 1 ghi chú/nhóm (`!groups.Add(group.Id)`), chưa sử dụng giá trị `group.MaxSelections > 1`. |
| **QS-06** | `W12` — `OrderService.cs:42, 57, 60–72, 94`; `OrdersController.cs:24–25` | Tràn số ở dòng 42, 57 trả phản hồi 400 khác với tràn số tổng ở dòng 63; tính lặp tổng tiền hai lần. |
| **QS-07** | `W15` — `OrderService.cs:82–84, 118–127` | Gọi `RollbackTransactionAsync` trong `catch` chưa rõ cơ chế xử lý nếu kết nối/giao dịch đã bị đóng trước đó. |
| **QS-08** | `W16` — `OrdersController.cs:19–28` | Ngoại lệ ngoài 4 nhánh `catch` (`DbUpdateException`, `SqlException` khác `51001`, `OperationCanceledException`) phụ thuộc middleware chung. |
| **QS-09** | `W17` — `OrderService.cs:96–116`; `Contracts.cs:26–31` | API chưa có khóa idempotency khi người dùng gửi lại request do gián đoạn mạng sau commit (câu hỏi nghiệp vụ/thiết kế). |

### 4.2. Chi tiết từng quan sát và đề nghị xác minh

- **QS-01 (`W03` — `OrdersController.cs:13`)**
  - **Mô tả & điều kiện:** `UserId` được lấy bằng `int.Parse` trực tiếp trên `User.FindFirst("sub")!.Value`, không kiểm tra null hoặc dùng `int.TryParse`.
  - **Ảnh hưởng tiềm ẩn cần xác minh:** Nếu JWT hợp lệ về chữ ký nhưng thiếu claim `"sub"` hoặc sai định dạng số (ví dụ khi thay đổi cấu hình ánh xạ claim), API có thể ném `NullReferenceException` hoặc `FormatException` (HTTP 500) thay vì từ chối 401.
  - **Đề nghị trong phiên:** Nhờ Người trình bày giải thích cấu hình JWT `MapInboundClaims` và hỏi nhóm có nên chuẩn hóa kiểm tra claim an toàn trả 401 không.

- **QS-02 (`W04` — `Contracts.cs:26–31`; `OrderService.cs:13–16, 79`)**
  - **Mô tả & điều kiện:** DTO đã chặn trường lạ bằng `JsonUnmappedMemberHandling.Disallow`, nhưng `OrderService.CreateAsync` (dòng 79) và `PriceItems` (dòng 15) chưa kiểm tra `request is null` trước khi truy cập `request.BranchId` và `request.Items`.
  - **Ảnh hưởng tiềm ẩn cần xác minh:** Ở tầng HTTP `[ApiController]` thường chặn body null thành 400, nhưng nếu gọi trực tiếp service từ tầng khác hoặc mã kiểm thử với `request = null` sẽ phát sinh `NullReferenceException` thay vì `OrderValidationException`.
  - **Đề nghị trong phiên:** Xác nhận mức độ phòng thủ cần thiết ở tầng Application đối với tham số `request = null`.

- **QS-03 (`W05`, `W15` — `OrderService.cs:79–94`)**
  - **Mô tả & điều kiện:** `CreateAsync` chỉ kiểm tra `request.BranchId <= 0` trước khi gọi `BeginTransactionAsync` (dòng 82). Các lỗi cấu trúc cơ bản như `Items` rỗng, `Quantity <= 0`, `ProductSizeId <= 0` chỉ được kiểm tra tại `PriceItems` (dòng 93) sau khi đã mở giao dịch CSDL và đọc toàn bộ menu.
  - **Ảnh hưởng tiềm ẩn cần xác minh:** Gây mở/rollback giao dịch CSDL và truy vấn menu không cần thiết cho các request sai cấu trúc hiển nhiên.
  - **Đề nghị trong phiên:** Hỏi Người trình bày việc mở giao dịch sớm có nhằm giữ nhất quán đọc menu hay có thể tách phần kiểm tra cấu trúc request ra trước `BeginTransactionAsync`.

- **QS-04 (`W08` — `OrderService.cs:15–26`)**
  - **Mô tả & điều kiện:** Mã nguồn đặt các ngưỡng 1..100 dòng món, 1..999 ly/dòng, tối đa 100 topping/ghi chú; đồng thời dùng `SingleOrDefault` (dòng 24) và `Single` (dòng 26) khi tra cứu `ProductSizeId`.
  - **Ảnh hưởng tiềm ẩn cần xác minh:** (1) Các ngưỡng 100/999 chưa thấy ghi trong `docs/mvp-scope.md`; (2) Nếu dữ liệu menu bị cấu hình trùng `ProductSizeId`, `SingleOrDefault`/`Single` sẽ ném `InvalidOperationException` (HTTP 500).
  - **Đề nghị trong phiên:** Xác nhận các ngưỡng số lượng có phải tiêu chí chấp nhận chính thức không và ràng buộc khóa duy nhất ở CSDL đã đảm bảo không trùng `ProductSizeId` trong `OrderMenu` chưa.

- **QS-05 (`W10` — `OrderService.cs:46–55`; `Contracts.cs:23`)**
  - **Mô tả & điều kiện:** `MenuNoteGroup` khai báo `int MaxSelections` (`Contracts.cs:23`), nhưng `OrderService.cs:53–54` kiểm tra `!groups.Add(group.Id)` và trả thông báo `"mỗi nhóm được chọn tối đa một lựa chọn"`, ép cứng tối đa 1 lựa chọn cho mọi nhóm kể cả khi `MaxSelections > 1`.
  - **Ảnh hưởng tiềm ẩn cần xác minh:** Nếu dữ liệu CSDL cấu hình một nhóm ghi chú cho phép chọn nhiều hơn 1 tùy chọn (`MaxSelections >= 2`), đơn hợp lệ có thể bị từ chối sai.
  - **Đề nghị trong phiên:** Làm rõ trực tiếp với nhóm: yêu cầu nghiệp vụ là luôn chỉ chọn tối đa 1 ghi chú/nhóm, hay cần sửa mã kiểm tra theo đúng `group.MaxSelections`.

- **QS-06 (`W12` — `OrderService.cs:42, 57, 60–72, 93–94`; `OrdersController.cs:24–25`)**
  - **Mô tả & điều kiện:** (1) Phép tính `checked(...)` ở dòng 42 (giá 1 ly) và dòng 57 (thành tiền dòng) nằm ngoài khối `try/catch (OverflowException)` ở dòng 62–67, nên trả về `Problem(400, title: "Giá trị vượt giới hạn")` (không có `detail`) thay vì `OrderValidationException` (`title: "Dữ liệu không hợp lệ"`, `detail: "Giá trị đơn vượt giới hạn."`) như khi tràn tổng ở dòng 63; (2) Dòng 94 cộng lại `total` lần 2 sau khi `PriceItems` đã kiểm tra biên `DECIMAL(18,2)` ở dòng 69.
  - **Ảnh hưởng tiềm ẩn cần xác minh:** Phản hồi HTTP 400 cho cùng nhóm lỗi tràn số không đồng nhất về tiêu đề/chi tiết; logic tính tổng bị lặp.
  - **Đề nghị trong phiên:** Xác nhận có cần thống nhất phản hồi 400 cho mọi nhánh tràn số và đối chiếu với hợp đồng API không.

- **QS-07 (`W15` — `OrderService.cs:82–84, 118–127`)**
  - **Mô tả & điều kiện:** Cả hai khối `catch` đều gọi `await work.RollbackTransactionAsync(CancellationToken.None)` mà chưa thấy xử lý trường hợp kết nối CSDL đã ngắt hoặc giao dịch đã bị đóng trước đó.
  - **Ảnh hưởng tiềm ẩn cần xác minh:** Nếu `RollbackTransactionAsync` phát sinh ngoại lệ phụ, ngoại lệ ban đầu có thể bị che lấp gây khó truy vết sự cố.
  - **Đề nghị trong phiên:** Hỏi Người trình bày cách `UnitOfWork.RollbackTransactionAsync` xử lý khi giao dịch không còn hiệu lực.

- **QS-08 (`W16` — `OrdersController.cs:19–28`)**
  - **Mô tả & điều kiện:** `CreateAsync` chỉ bắt 4 loại ngoại lệ cụ thể; các ngoại lệ khác như `DbUpdateException`, `SqlException` (khác mã `51001`) hoặc `OperationCanceledException` (client hủy request) không được bắt tại controller.
  - **Ảnh hưởng tiềm ẩn cần xác minh:** Cần bảo đảm môi trường chạy không rò rỉ thông tin kỹ thuật nội bộ (stack trace/SQL) và trả mã HTTP phù hợp khi kết nối bị hủy.
  - **Đề nghị trong phiên:** Đối chiếu cấu hình xử lý ngoại lệ toàn cục trong `BranchFlow.Api/Program.cs` (hoặc xác minh riêng ở môi trường chạy).

- **QS-09 (`W17` — `OrderService.cs:96–116`; `Contracts.cs:26–31`)**
  - **Mô tả & điều kiện:** `CreateOrderRequest` không có `IdempotencyKey` hay `ClientRequestId`. Sau khi `CommitTransactionAsync` (dòng 114) thành công, nếu kết nối bị gián đoạn trước khi trình duyệt nhận 201 Created và người dùng gửi lại cùng giỏ hàng, API sẽ cấp mã mới và lưu thêm đơn thứ hai.
  - **Ảnh hưởng tiềm ẩn cần xác minh:** Nguy cơ phát sinh đơn trùng và lệch doanh thu nếu người dùng gửi lại khi gặp kết quả chưa xác định.
  - **Đề nghị trong phiên (câu hỏi cần làm rõ, chưa kết luận lỗi):** Yêu cầu MVP có bắt buộc cơ chế chống gửi trùng ở API không, hay chấp nhận cơ chế khóa gửi lại phía Web kết hợp hướng dẫn nhân viên kiểm tra lịch sử đơn? Nếu cần xác minh hành vi runtime, lập hoạt động kiểm thử riêng có môi trường và minh chứng.

---

## 5. Câu hỏi làm rõ bổ sung cho phiên Walkthrough (Theo 3 tình huống)

1. **`CH-01` (Chuẩn bị — W01):** Trước phiên dự kiến `17/12/2026`, nhóm giữ nguyên phiên bản đối chiếu `8f56909` hay cập nhật sang phiên bản mới hơn nếu có thay đổi mã nguồn?
2. **`CH-02` (Tình huống 1 — W02):** Cấu hình xác thực JWT ở `BranchFlow.Api` có ràng buộc chính xác vai trò `"EMPLOYEE"` và chặn các vai trò khác (`OWNER`, `ADMIN_TONG`, `ADMIN_BRANCH`) tạo đơn không?
3. **`CH-03` (Tình huống 2 — W06):** Trong `IBranchAccessService.HasBranchScopeAsync`, hệ thống có kiểm tra đồng thời trạng thái kích hoạt của nhân viên và phân công chi nhánh còn hiệu lực tại thời điểm gọi API không (phòng trường hợp token cũ vẫn còn hạn sau khi nhân viên bị khóa hoặc đổi chi nhánh)?
4. **`CH-04` (Tình huống 2 — W07):** Thủ tục `dbo.usp_GetNextOrderCode` ném lỗi số `51001` trong đúng các điều kiện nào (chi nhánh không tồn tại hay chi nhánh ngừng hoạt động)? Có cần đối chiếu thêm định nghĩa thủ tục trong `database/001-baseline.sql` trong phiên không?
5. **`CH-05` (Tình huống 2 — W09):** Khi dữ liệu CSDL cấu hình `Topping.MaxQuantity > 3` (ví dụ 5), yêu cầu nghiệp vụ ưu tiên trần cứng 3 theo `docs/mvp-scope.md` (dòng 37) hay theo cấu hình `MaxQuantity` trong CSDL?
6. **`CH-06` (Tình huống 1 — W13):** Đơn tạo mới luôn nhận trạng thái `"COMPLETED"` ngay khi lưu thành công có phù hợp phạm vi MVP và có ảnh hưởng gì tới luồng Admin sửa/hủy đơn sau đó không?

---

## 6. Ghi nhận giới hạn và công việc chờ sau phiên

- **Phân biệt rõ trạng thái:** Toàn bộ tài liệu này là kết quả đọc mã chuẩn bị độc lập của Người rà soát (`BT06`), không phải biên bản họp, không phải kết luận tập thể và không tự coi bất kỳ quan sát nào là lỗi đã xác nhận.
- **Đối chiếu lại trước phiên 17/12/2026:** Trước khi tổ chức phiên Walkthrough dự kiến lúc `08:00 ngày 17/12/2026`, cần kiểm tra lại phiên bản mã nguồn đang áp dụng và cập nhật lại số dòng/nhận xét nếu mã nguồn thay đổi so với `8f56909e3088f2d9712ef65f5ddaab11275d64ea`.
- **Không thay thế kiểm thử thực thi:** Các điểm `QS-01`–`QS-09` nếu được nhóm thống nhất cần kiểm chứng hành vi thực tế sẽ được chuyển thành hạng mục kiểm thử riêng với môi trường, phiên bản và bằng chứng cụ thể.
- **Chờ đầu vào tiếp theo:** Phiên Walkthrough thực tế của đủ 4 thành viên, biên bản do Thư ký (Bá Thành Chí Khang) ghi nhận và quyết định thống nhất của nhóm cho từng quan sát.
