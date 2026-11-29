# T14 — Khung bộ Slide (20 trang), Phân vai và Kịch bản Thuyết trình (Dự thảo chờ T12)

> **Thông tin trạng thái tài liệu (T14 — KAN-17):**
> - **Người phụ trách:** Nguyễn Công Thành (Nhóm 7 — SQA/QC UEH).
> - **Phiên bản:** Khung dự thảo `v0.1` ngày `29/11/2026` (hạn nội bộ: `05/12/2026`).
> - **Điều kiện phụ thuộc:** `T14` phụ thuộc trực tiếp vào **`T12` (Tổng hợp báo cáo 5 chương và phụ lục — Nguyễn Đặng Hòa Thuận)**. Vì hiện tại `T03`, `T04`, `T09`, `T12`, `T16`, `T17` chưa hoàn tất, tài liệu này xây dựng sẵn **cấu trúc 20 slide chuẩn (khung 15–25 trang UEH)**, điền trước các số liệu đã có bằng chứng thật (`T01`, `T02 v0.1`, `T05`, `T06`, `T07`, `T08`, `T11`, `T13`) và đánh dấu rõ **`[CHỜ T12 / T09 / T04]`** ở các phần chưa chốt. **Chỉ xuất bản tệp `.pptx` chính thức sau khi `T12` được nhóm thống nhất để tránh lệch số liệu giữa slide và báo cáo.**

---

## 1. Cấu trúc tổng thể bộ 20 Slide và Phân vai thuyết trình (Dự kiến ~18 phút)

| Nhóm Slide | Slide | Nội dung chính | Người trình bày dự kiến | Thời lượng | Nguồn đối chiếu & Tình trạng |
|---|---:|---|---|---:|---|
| **Mở đầu & Chương 1** | 1–4 | Bìa, Bối cảnh & Bài toán, Kiến trúc BranchFlow, Phạm vi MVP (`P01–P08`) & Phần hoãn | **Nguyễn Đặng Hòa Thuận** (Nhóm trưởng) | 3,5 phút | Đã có `T01` (28/11); *chờ chốt `T03`/`T12`* |
| **Chương 2 & Chương 3** | 5–9 | Yêu cầu chất lượng (`31 FR MVP + 8 NFR`), Kế hoạch QA/QC, Môi trường & Dữ liệu thử (`T06`), Phân tích & Đánh giá chất lượng | **Nguyễn Phước Thuần** | 4,5 phút | Đã có `T02 v0.1`, `T06`; **`[CHỜ T04, T09, T16, T17]`** |
| **Chương 4 (QC & Lỗi)** | 10–14 | Thiết kế 47 Test Case & RTM (`T05`), Kết quả thực thi `T07` (`39/47 Pass`), Phân tách nguồn (`Local` vs `Azure`), Quản lý lỗi (`BUG-T07-01`, `KH-ENV-01`, Walkthrough `QS-01`–`09`), Demo minh chứng & giới hạn | **Nguyễn Công Thành** | 5,0 phút | **Đã có số liệu thật `T05`, `T07`, `T08`**; *chờ cập nhật nếu chạy thêm 4 ca UI* |
| **Dashboard & Chương 5** | 15–19 | Dashboard kiểm thử (`T13`), 7 Giải pháp cải tiến (`CI01–CI07`), Kế hoạch & chỉ số đo hiệu quả, Tổng kết & Bài học kinh nghiệm | **Bá Thành Chí Khang** | 4,5 phút | Đã có nháp `T11`, `T13`, `T18`; *chờ đồng bộ `T07` & `T09`* |
| **Kết thúc** | 20 | Cảm ơn & Hỏi đáp (Q&A) — Phân công đầu mối trả lời theo mảng | Cả 4 thành viên | 0,5 phút | Sẵn sàng |

---

## 2. Dàn ý chi tiết từng Slide (20 trang)

### Phần 1 — Tổng quan & Phạm vi (Slide 1–4 — Nguyễn Đặng Hòa Thuận)
- **Slide 1 (Trang bìa):** Tên đề tài *Đánh giá và Kiểm soát Chất lượng Hệ thống Quản lý Chuỗi Cửa hàng Đồ uống BranchFlow*; Học phần SQA/QC — UEH; Nhóm 7 (Thuận, Thuần, Thành, Khang); Học kỳ 2026.
- **Slide 2 (Bối cảnh & Vấn đề):** Tham khảo quy trình bán mang đi tại Sâm thảo mộc Tuấn Kiệt (1 chi nhánh thực tế; 3 chi nhánh demo là dữ liệu giả lập); nêu rõ 4 nguy cơ nghiên cứu (sót đơn, lệch kho, tổng hợp doanh thu, minh bạch lương) và ghi rõ chưa có khảo sát định lượng độc lập.
- **Slide 3 (Tổng quan hệ thống BranchFlow):** Công nghệ `.NET 10`, Blazor Web App Interactive Server, ASP.NET Core Web API (JWT HS256), EF Core Database First, SQL Server; luồng kiến trúc phân lớp; 4 vai trò RBAC (`Owner`, `Admin Tổng`, `Admin Chi nhánh`, `Employee`).
- **Slide 4 (Phạm vi kiểm thử MVP `P01–P08` & Phần hoãn — `T01`):** Liệt kê gọn 8 nhóm trong phạm vi (`P01`–`P08`) và hộp riêng *Ngoài phạm vi / Hoãn* (bảng lương, điều chuyển, kiểm kê/duyệt phiếu, báo sai nhiều bước, dashboard nâng cao, kiểm tải mở rộng; bán hàng không tự trừ kho).

### Phần 2 — Yêu cầu chất lượng, Kế hoạch & Đánh giá (Slide 5–9 — Nguyễn Phước Thuần)
- **Slide 5 (Chuẩn hóa yêu cầu chất lượng — `T02`):** Phân loại 39 FR gốc thành **20 giữ lại + 11 làm rõ MVP + 8 hoãn** cùng **8 NFR** (5 bắt buộc: bảo mật mật khẩu, phân quyền server, responsive, ổn định giao dịch, toàn vẹn dữ liệu; 3 nên có: hiệu năng, sử dụng, tương thích).
- **Slide 6 (Kế hoạch QA/QC & Quy trình nhóm):** `[CHỜ T04 & T16]` — Mốc kế hoạch, phân công vai trò, tiêu chí vào/ra, hoạt động QA (Walkthrough luồng tạo đơn) và QC (kiểm thử chức năng, tích hợp, hồi quy).
- **Slide 7 (Môi trường & Dữ liệu thử — `T06`):** Tách rõ 2 môi trường: (1) Local Windows / `.NET 10` Release / SQL Server `BranchFlow_Test` tại commit `a7f0115`; (2) Azure public demo (`branchflow-team-web-khang153.azurewebsites.net`, SHA binary chưa xác nhận trực tiếp); 4 tài khoản demo không lộ mật khẩu.
- **Slide 8 (Đánh giá chất lượng theo đặc tính ISO/IEC 25010 — `T09`):** `[CHỜ T09 & T17]` — Chèn bảng điểm/nhận định cho $\ge 4$ đặc tính chất lượng (Tính đúng chức năng, Bảo mật/Phân quyền, Độ tin cậy/Giao dịch, Khả năng sử dụng/Responsive) từ kết quả thật.
- **Slide 9 (Tổng hợp điểm mạnh & khoảng trống chất lượng):** `[CHỜ T09 & T17]` — Tóm tắt điểm đạt có bằng chứng và các giới hạn đánh giá (chưa có Android thật, chưa đo tải 10 CCU, chưa tổ chức Usability 3 người).

### Phần 3 — Kiểm soát chất lượng, Thực thi Test Case & Quản lý lỗi (Slide 10–14 — Nguyễn Công Thành)
- **Slide 10 (Thiết kế bộ 47 Test Case & Ma trận truy vết RTM — `T05`):** Biểu đồ phân bố 47 ca trên 9 nhóm (`P01`–`P08` + `NFR`), phủ `31/31 FR MVP` & `8/8 NFR`, đủ 4 dạng tình huống (Thành công, Sai dữ liệu, Biên, Trái quyền); nhấn mạnh tách riêng 8 FR hoãn và quy ước 1 ca tích hợp kho (`TC-STK-01`).
- **Slide 11 (Kết quả thực thi T07 — Local `a7f0115` / `BranchFlow_Test`):** Con số nổi bật: **`39 Pass` | `0 Fail` | `4 Blocked` | `4 Not Run`** trên tổng `47` TC (tỷ lệ thực thi `82,98%`, tỷ lệ đạt bộ đã chạy `100%`). Bảng nhỏ kết quả theo nhóm `P01`–`P08` & `NFR`.
- **Slide 12 (Tách bạch nguồn bằng chứng kiểm thử):** Sơ đồ 3 lớp minh chứng độc lập (không cộng gộp): (1) `47 TC` T05/T07 (`39/47 Pass` local); (2) `128` test tự động `t07-dotnet-test.trx` (`126 Passed / 2 Failed`); (3) `108` phép kiểm HTTP/API & Web Azure ngày `22/11` của Khang (`95/96` lần đầu + retest `RT-002` -> `108/108` hiệu lực).
- **Slide 13 (Quản lý lỗi & Phân loại 4 nhóm bản ghi — `T07` & `T08`):** Quy trình 6 trạng thái lỗi + bảng phân tách rõ: `0` lỗi nghiệp vụ xác nhận trong mẫu đã chạy; `1` lỗi hạ tầng test tự động **`BUG-T07-01`** (`FixedTimeProvider` 07/11 < seed 10/11, trạng thái Mới); `1` sự cố môi trường **`KH-ENV-01`** (timeout/mất phản hồi `KH-085`, retest `RT-002` đạt `409`); `9` quan sát Walkthrough **`QS-01`–`QS-09`** (chưa kết luận lỗi).
- **Slide 14 (Minh chứng tiêu biểu & 8 ca chưa hoàn tất):** Chèn ảnh cắt gọn log đối chiếu vòng đời doanh thu (`0đ -> 51.000đ -> 51.000đ -> 102.000đ -> 0đ`), tồn kho biên (`7 -> 9 -> 0 -> chặn âm`), và nêu trung thực `4 Blocked` (`Q-02`, `04`, `05`, `06`) + `4 Not Run` (UI tương tác cần chạy bổ sung).

### Phần 4 — Dashboard & Giải pháp cải tiến (Slide 15–19 — Bá Thành Chí Khang)
- **Slide 15 (Dashboard kết quả kiểm thử — `T13`):** Chèn ảnh chụp Dashboard `BranchFlow_Dashboard_Khang.html` `[CHỜ CẬP NHẬT DỮ LIỆU T07]` kèm chú thích mẫu số, thời điểm và giới hạn.
- **Slide 16 (Nhóm giải pháp ưu tiên P1 — `CI01`, `CI02`, `CI06`, `CI07`):** Chốt SHA deploy & phạm vi; bổ sung kiểm thử UI/responsive & các ca chưa chạy; diễn tập khôi phục DB trên bản sao; chuẩn hóa đồng bộ dữ liệu thống kê & quản lý lỗi.
- **Slide 17 (Nhóm giải pháp ưu tiên P2 — `CI03`, `CI04`, `CI05` & khắc phục `BUG-T07-01`):** Chẩn đoán log gián đoạn phản hồi; thống nhất nghiệp vụ idempotency (`QS-09`) và `MaxSelections` (`QS-05`) tại phiên Walkthrough; sửa mốc thời gian fixture trong integration test (`BUG-T07-01`).
- **Slide 18 (Kế hoạch triển khai & Chỉ số đo hiệu quả cải tiến):** Bảng chỉ số đo từ `T11`/`T18` (tỷ lệ thực thi, tỷ lệ đạt tách riêng `Not Run`/`Blocked`, khả năng truy vết, tỷ lệ retest đạt, kết quả restore drill) — nhấn mạnh phân biệt đề xuất với cải tiến đã kiểm chứng.
- **Slide 19 (Kết luận & Bài học kinh nghiệm Nhóm 7):** `[CHỜ T12]` — Tóm tắt giá trị đạt được của quy trình SQA/QC, bài học về quản lý phạm vi MVP, truy vết minh chứng và phối hợp 4 thành viên.

### Phần 5 — Kết thúc & Hỏi đáp (Slide 20)
- **Slide 20 (Cảm ơn & Q&A):** Lời cảm ơn giảng viên; phân công sẵn đầu mối trả lời câu hỏi phản biện:
  - Phạm vi, quản lý dự án & tổng hợp báo cáo: **Thuận**.
  - Yêu cầu chất lượng, kế hoạch SQA & đánh giá chất lượng: **Thuần**.
  - Bộ 47 Test Case, thực thi T07, lỗi `BUG-T07-01` & Walkthrough rà soát mã: **Thành**.
  - Môi trường Azure/T06, Bug Report `KH-ENV-01`, Dashboard & Giải pháp cải tiến: **Khang**.

---

## 3. Kế hoạch tập thuyết trình (Checklist chuẩn bị trước ngày báo cáo)

1. **Bước 1 (Sau khi `T12` hoàn tất):** Cập nhật toàn bộ các ô `[CHỜ T12 / T09 / T04]` trên slide sao cho khớp 100% số liệu, bảng và biểu đồ trong báo cáo Word `T12`, sau đó xuất bản tệp `.pptx` chính thức (15–25 slide).
2. **Bước 2 (Chạy thử toàn nhóm — 1 lượt 30 phút):** Mỗi thành viên trình bày đúng phần slide được phân công, bấm giờ mục tiêu tổng 16–18 phút (dư thời gian cho phần hỏi đáp của giảng viên).
3. **Bước 3 (Kiểm tra cuối trước khi nộp `T15`):** Kiểm tra lỗi chính tả, độ tương phản chữ, cỡ chữ tối thiểu `18pt` trên slide, không lộ mật khẩu/token trong bất kỳ ảnh chụp màn hình nào.
