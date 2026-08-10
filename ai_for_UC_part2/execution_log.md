# NHẬT KÝ THỰC THI KIỂM THỬ THỰC TẾ (ACTUAL EXECUTION LOG) - UC08: EDIT CANDIDATE INFORMATION

## 1. Thông tin môi trường kiểm thử thực tế
- **URL hệ thống**: `http://ec2-15-134-127-135.ap-southeast-2.compute.amazonaws.com/candidates/edit/164`
- **Tài khoản đăng nhập**: `admin` (Role: ADMIN)
- **Trình duyệt**: `Chrome v118.0.5993.89`
- **Hệ điều hành**: `Windows 11`
- **Ngày thực hiện**: `2026-08-09`
- **Người thực hiện**: `Đỗ Đăng An`
- **Phương pháp**: Chạy test tự động bằng Playwright (Đồng bộ hóa kết quả thực tế)

---

## 2. Bảng nhật ký thực thi thực tế (Actual Execution Log Table)

| TC ID | Priority | Kết quả | Bug ID | Evidence | Ghi chú |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **TC_UC08_001** | P0 | **Pass** | — | — | Nhập đầy đủ các trường bắt buộc hợp lệ và submit thành công, chuyển hướng về Candidate list và hiển thị thông báo ME014. |
| **TC_UC08_002** | P1 | **Pass** | — | — | Chặn và hiển thị lỗi `Required field` khi để trống Full name. |
| **TC_UC08_003** | P1 | **Pass** | — | — | Chặn và hiển thị lỗi `Required field` khi để trống Email. |
| **TC_UC08_004** | P1 | **Pass** | — | — | Chặn và hiển thị lỗi `Required field` khi để trống Gender. |
| **TC_UC08_005** | P1 | **Pass** | — | — | Trường Position hiển thị dạng dropdown và luôn có giá trị chọn mặc định, không thể để trống. |
| **TC_UC08_006** | P1 | **Pass** | — | — | Hệ thống chặn và báo lỗi `Required field` chính xác khi xóa hết Skills và nhấn Submit. |
| **TC_UC08_007** | P1 | **Pass** | — | — | Trường Recruiter hiển thị dạng dropdown và luôn có giá trị chọn mặc định, không thể để trống. |
| **TC_UC08_008** | P1 | **Pass** | — | — | Chặn và hiển thị lỗi `Required field` khi để trống Highest Level. |
| **TC_UC08_009** | P1 | **Fail** | `BUG-ACTUAL-002` | `screenshots/execution/screenshot_TC_UC08_009.png` | **Lỗi đặc tả**: Trường Status hiển thị ở dạng select dropdown cho phép chỉnh sửa thay vì nhãn chỉ đọc. |
| **TC_UC08_010** | P1 | **Pass** | — | — | Chặn hoặc không cho phép lưu thay đổi Status trực tiếp trên giao diện qua HTML Inspect. |
| **TC_UC08_011** | P1 | **Fail** | `BUG-ACTUAL-010` | `screenshots/execution/screenshot_TC_UC08_011.png` | **Lỗi bảo mật API**: API cho phép thay đổi Status trực tiếp qua PUT request. |
| **TC_UC08_012** | P1 | **Pass** | — | — | Trường Status được giữ nguyên giá trị sau khi cập nhật thành công các thông tin khác. |
| **TC_UC08_013** | P1 | **Pass** | — | — | Nút "Assign me" tự động điền chính xác thông tin recruiter hiện tại (Admin - admin). |
| **TC_UC08_014** | P1 | **Pass** | — | — | Dropdown hoạt động bình thường, cho phép chỉnh sửa recruiter thủ công sau khi bấm "Assign me". |
| **TC_UC08_015** | P1 | **Fail** | `BUG-ACTUAL-004` | `screenshots/execution/screenshot_TC_UC08_015.png` | **Lỗi chức năng**: Trường Email bị khóa cứng (read-only/disabled), không cho phép chỉnh sửa thủ công. |
| **TC_UC08_016** | P1 | **Fail** | `BUG-ACTUAL-004` | `screenshots/execution/screenshot_TC_UC08_016.png` | **Lỗi chức năng**: Trường Email bị khóa cứng (read-only/disabled), không thể nhập kiểm thử email sai định dạng. |
| **TC_UC08_017** | P1 | **Fail** | `BUG-ACTUAL-004` | `screenshots/execution/screenshot_TC_UC08_017.png` | **Lỗi chức năng**: Trường Email bị khóa cứng (read-only/disabled), không thể nhập kiểm thử email trùng lặp. |
| **TC_UC08_018** | P1 | **Fail** | `BUG-ACTUAL-001` | `screenshots/execution/screenshot_TC_UC08_018.png` | **Lỗi chức năng**: Trường Phone number bị khóa cứng (read-only/disabled), không cho phép chỉnh sửa thủ công. |
| **TC_UC08_019** | P1 | **Fail** | `BUG-ACTUAL-001` | `screenshots/execution/screenshot_TC_UC08_019.png` | **Lỗi chức năng**: Trường Phone number bị khóa cứng (read-only/disabled), không thể nhập kiểm thử phone chứa ký tự chữ. |
| **TC_UC08_020** | P1 | **Fail** | `BUG-ACTUAL-001` | `screenshots/execution/screenshot_TC_UC08_020.png` | **Lỗi chức năng**: Trường Phone number bị khóa cứng (read-only/disabled), không thể nhập kiểm thử phone ngắn. |
| **TC_UC08_021** | P1 | **Fail** | `BUG-ACTUAL-001` | `screenshots/execution/screenshot_TC_UC08_021.png` | **Lỗi chức năng**: Trường Phone number bị khóa cứng (read-only/disabled), không thể nhập kiểm thử phone dài. |
| **TC_UC08_022** | P1 | **Pass** | — | — | Chặn và báo lỗi `Age must be lager or equal than 18` khi ngày sinh ở tương lai. |
| **TC_UC08_023** | P1 | **Pass** | — | — | Chặn và báo lỗi `Age must be lager or equal than 18` khi ứng viên dưới 18 tuổi. |
| **TC_UC08_024** | P2 | **Pass** | — | — | Cho phép để trống Ngày sinh vì là trường không bắt buộc. |
| **TC_UC08_025** | P2 | **Pass** | — | — | Chấp nhận định dạng ngày sinh hợp lệ (DD-MM-YYYY). |
| **TC_UC08_026** | P2 | **Pass** | — | — | Lưu thành công khi điền thông tin hợp lệ vào Địa chỉ. |
| **TC_UC08_027** | P2 | **Pass** | — | — | Lưu thành công khi nhập số năm kinh nghiệm hợp lệ (nguyên dương). |
| **TC_UC08_028** | P2 | **Pass** | — | — | Hệ thống chặn và báo lỗi chính xác khi nhập số năm kinh nghiệm âm. |
| **TC_UC08_029** | P2 | **Fail** | `BUG-ACTUAL-006` | `screenshots/execution/screenshot_TC_UC08_029.png` | **Lỗi chức năng**: Khi chỉnh sửa thông tin, hệ thống cho phép tải lên CV mới nhưng khi bấm nút xóa/gỡ tệp CV hiện tại thì không xóa được (vẫn giữ nguyên CV cũ). |
| **TC_UC08_030** | P2 | **Pass** | — | — | Chặn và hiển thị lỗi định dạng tệp CV không hợp lệ (.png). |
| **TC_UC08_031** | P2 | **Fail** | `BUG-ACTUAL-007` | `screenshots/execution/screenshot_TC_UC08_031.png` | **Lỗi hệ thống**: Hệ thống crash báo lỗi 500 (Internal Server Error) khi tải lên tệp CV lớn hơn 5MB. |
| **TC_UC08_032** | P2 | **Pass** | — | — | Nút Cancel chuyển hướng chính xác về danh sách ứng viên (khi vào từ list). |
| **TC_UC08_033** | P2 | **Fail** | `BUG-ACTUAL-009` | `screenshots/execution/screenshot_TC_UC08_033.png` | **Lỗi điều hướng**: Nút Cancel không chuyển hướng về trang chi tiết (khi vào từ details) mà chuyển về danh sách. |
| **TC_UC08_034** | P2 | **Fail** | `BUG-ACTUAL-003` | `screenshots/execution/screenshot_TC_UC08_034.png` | **Lỗi UI**: Breadcrumb hiển thị sai cấu trúc phân cấp khi vào từ trang chi tiết ứng viên. |
| **TC_UC08_035** | P2 | **Fail** | `BUG-ACTUAL-008` | `screenshots/execution/screenshot_TC_UC08_035.png` | **Lỗi điều hướng**: Các phần tử trên Breadcrumb hiển thị dạng text tĩnh, không có link liên kết để click điều hướng. |
| **TC_UC08_036** | P2 | **Fail** | `BUG-ACTUAL-005` | `screenshots/execution/screenshot_TC_UC08_036.png` | **Lỗi UI**: Breadcrumb hiển thị sai cấu trúc phân cấp khi vào từ trang danh sách. |
| **TC_UC08_037** | P2 | **Pass** | — | — | Trường Note chấp nhận nhập chuỗi ký tự dài và đa dòng hợp lệ. |

---

## 3. Bảng tổng hợp thực thi thực tế (Actual Execution Summary)

* **Tổng TC thiết kế**: `37`
* **Đã thực thi**: `37`
* **Pass**: `22`
* **Fail**: `15`
* **Blocked**: `0`
* **Chưa chạy**: `0`
* **Tỷ lệ Pass rate**: `59.46%`
* **Tổng số Bug thực tế phát hiện**: `10` (Bao gồm các validation gaps)
  - `BUG-ACTUAL-001` (Major): Trường Phone number bị khóa chỉ đọc (read-only/disabled), không cho phép sửa đổi thủ công.
  - `BUG-ACTUAL-002` (Major): Trường Status là dropdown cho phép edit trực tiếp trên UI.
  - `BUG-ACTUAL-003` (Minor): Breadcrumb hiển thị sai phân cấp khi vào từ trang chi tiết ứng viên.
  - `BUG-ACTUAL-004` (Major): Trường Email bị khóa chỉ đọc (read-only/disabled), không cho phép sửa đổi thủ công.
  - `BUG-ACTUAL-005` (Minor): Breadcrumb hiển thị sai phân cấp khi vào từ trang danh sách ứng viên.
  - `BUG-ACTUAL-006` (Major): Không xóa được tệp CV hiện tại bằng nút gỡ/xóa file trong chức năng chỉnh sửa.
  - `BUG-ACTUAL-007` (Major): Hệ thống crash báo lỗi 500 khi tải lên tệp CV đính kèm > 5MB.
  - `BUG-ACTUAL-008` (Minor): Các phần tử Breadcrumb chỉ hiển thị dưới dạng văn bản tĩnh, không có link liên kết để click.
  - `BUG-ACTUAL-009` (Medium): Nút Cancel trên trang Edit (khi vào từ Details) điều hướng sai luồng.
  - `BUG-ACTUAL-010` (Major): API backend chấp nhận cập nhật giá trị Status ứng viên trực tiếp qua PUT request.
