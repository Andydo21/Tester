# Báo cáo Phân tích Lỗi (Root Cause Analysis - Giai đoạn A)
**Dự án:** Hệ thống Quản lý Tuyển dụng (UC08 - Edit Candidate)  
**Vai trò:** Senior QA Lead  
**Phạm vi phân tích:** Các lỗi quan trọng (`BUG-ACTUAL-001`, `BUG-ACTUAL-002`, `BUG-ACTUAL-004`)  

---

## 1. Phân tích Chi tiết Lỗi `BUG-ACTUAL-001` (Phone Number Read-Only)

### 1.1. Dòng sự kiện lỗi (Timeline)
- **T0 (Pre-condition):** User đăng nhập với quyền `admin` và truy cập vào danh sách candidate, sau đó chọn bản ghi ID `164` để chỉnh sửa.
- **T1:** Hệ thống gửi GET request tới API backend để lấy thông tin chi tiết ứng viên (`/api/candidates/164`).
- **T2:** API trả về payload JSON chứa dữ liệu ứng viên. Trong đó, trường `phone_number` có giá trị chuỗi hoặc bị gán thuộc tính `disabled: true` / `readOnly: true` từ cấu hình form frontend.
- **T3:** Giao diện (UI) render trường **Phone Number** (REF 10) dựa trên trạng thái bị vô hiệu hóa, khiến input chuyển sang màu xám (disabled/read-only).
- **T4:** User thực hiện click và thao tác gõ phím vào ô **Phone Number** $\rightarrow$ Không có sự kiện nhập liệu nào xảy ra do DOM element bị khóa (`pointer-events: none` hoặc thuộc tính HTML `disabled`).

### 1.2. Phân loại lỗi (Bug Classification)
- **Loại lỗi (Bug Type):** Frontend / UI Defect & Form Configuration Bug.
- **Thành phần (Component):** Candidate Edit Form (`CandidateEdit.tsx` / `phone_number` input component).

### 1.3. Đánh giá tác động (Impact Assessment)
- **Mức độ nghiêm trọng (Severity):** Major
- **Mức độ ưu tiên (Priority):** P1
- **Ảnh hưởng nghiệp vụ:** Vi phạm trực tiếp đặc tả UC08 (Mục 3 - REF 10 quy định "Editable phone number input"). Người dùng không thể cập nhật số điện thoại mới cho ứng viên qua màn hình chỉnh sửa, gây tắc nghẽn luồng nghiệp vụ cập nhật thông tin cá nhân.

### 1.4. Truy vết kiểm thử (Traceability / Mapping)
- **Test Case IDs:** `TC_UC08_018`, `TC_UC08_019`, `TC_UC08_020`, `TC_UC08_021`.
- **Business Rule / Spec Mapping:** UC08 - Section 3 (REF 10: Phone Number - Text Box - Number - Editable phone number input).

### 1.5. Bằng chứng còn thiếu để phân tích sâu hơn
- Đoạn mã nguồn (Source code) của component `CandidateEdit` tại hàm khởi tạo form (ví dụ: `form.control` hoặc `Formik` initialization) để kiểm tra xem thuộc tính `disabled` có bị cấu hình nhầm lẫn từ template khởi tạo form tạo mới (Create) sang form chỉnh sửa (Edit) hay không.
- Payload thực tế trả về từ API `GET /api/candidates/164` xem có chứa cờ quyền hạn phân rã (field-level permissions) hay không.

---

## 2. Phân tích Chi tiết Lỗi `BUG-ACTUAL-002` (Status Editable via Dropdown)

### 2.1. Dòng sự kiện lỗi (Timeline)
- **T0:** User (Admin/Recruiter) mở màn hình **Edit Candidate** cho bản ghi bất kỳ.
- **T1:** Frontend render form chỉnh sửa, gọi component UI cho trường **Status** (REF 13).
- **T2:** Do lập trình viên sử dụng nhầm component chọn (Dropdown/Combobox) thay vì hiển thị dạng văn bản tĩnh (Label), trường Status hiển thị danh sách các trạng thái ứng viên.
- **T3:** User tương tác chọn một giá trị trạng thái mới từ dropdown $\rightarrow$ Giá trị trên giao diện thay đổi thành công mà không bị chặn lại.

### 2.2. Phân loại lỗi (Bug Classification)
- **Loại lỗi (Bug Type):** Frontend UI Component Misuse & Business Logic Enforcement Defect.
- **Thành phần (Component):** Candidate Edit Form (`Status` Field Component).

### 2.3. Đánh giá tác động (Impact Assessment)
- **Mức độ nghiêm trọng (Severity):** Major
- **Mức độ ưu tiên (Priority):** P1
- **Ảnh hưởng nghiệp vụ:** Vi phạm nghiêm trọng Business Rule `BR-02` ("Status is not editable by the user") và `BR-03` ("System automatically changes the status once the interview schedule or offer is updated"). Cho phép người dùng can thiệp thủ công vào trạng thái quy trình tuyển dụng, gây sai lệch dữ liệu luồng tuyển dụng (Pipeline integrity).

### 2.4. Truy vết kiểm thử (Traceability / Mapping)
- **Test Case IDs:** `TC_UC08_009`.
- **Business Rule / Spec Mapping:** 
  - UC08 - Section 3 (REF 13: Status - Label - Text - Displays status and is not editable).
  - Business Rules: `BR-02`, `BR-03`.

### 2.5. Bằng chứng còn thiếu để phân tích sâu hơn
- Code template của màn hình Edit (`CandidateEdit.tsx`) tại vị trí render trường Status xem tại sao lại dùng `<Select>` thay vì `<Label>`.
- Kiểm tra thêm `BUG-ACTUAL-010` để xem API backend có thực hiện validate và từ chối trường Status khi nhận request cập nhật hay không (hiện tại BUG-ACTUAL-010 cho thấy backend cũng đang hở lỗ hổng này).

---

## 3. Phân tích Chi tiết Lỗi `BUG-ACTUAL-004` (Email Read-Only)

### 3.1. Dòng sự kiện lỗi (Timeline)
- **T0:** User đăng nhập và điều hướng đến màn hình **Edit Candidate** của bản ghi ID `164`.
- **T1:** Hệ thống render giao diện chỉnh sửa, trong đó trường **Email** (REF 6) được gán thuộc tính vô hiệu hóa (`disabled` hoặc `readOnly`).
- **T2:** User click vào ô Email và cố gắng chỉnh sửa địa chỉ email.
- **T3:** Giao diện từ chối nhận input, không cho phép thay đổi dữ liệu trường Email.

### 3.2. Phân loại lỗi (Bug Classification)
- **Loại lỗi (Bug Type):** Frontend Component Configuration Defect.
- **Thành phần (Component):** Candidate Edit Form (`Email` input field).

### 3.3. Đánh giá tác động (Impact Assessment)
- **Mức độ nghiêm trọng (Severity):** Major
- **Mức độ ưu tiên (Priority):** P1
- **Ảnh hưởng nghiệp vụ:** Vi phạm đặc tả UC08 (Mục 3 - REF 6 quy định "Editable email input"). Ngăn cản người dùng cập nhật thông tin định danh/liên lạc quan trọng của ứng viên khi có thay đổi.

### 3.4. Truy vết kiểm thử (Traceability / Mapping)
- **Test Case IDs:** `TC_UC08_015`, `TC_UC08_016`, `TC_UC08_017`.
- **Business Rule / Spec Mapping:** UC08 - Section 3 (REF 6: Email - Text Box - Text - Editable email input).

### 3.5. Bằng chứng còn thiếu để phân tích sâu hơn
- File cấu hình schema validation (ví dụ: `Yup` hoặc `Zod` schema ở frontend) xem trường Email có bị cấu hình dạng `.disabled()` hoặc `.readonly()` ở tầng định nghĩa form hay không.

---

## Tổng kết Phân tích (QA Lead Recommendations)
Cả ba lỗi trên (`BUG-ACTUAL-001`, `BUG-ACTUAL-002`, `BUG-ACTUAL-004`) đều tập trung vào việc **sai lệch thiết kế giao diện và vi phạm quy tắc nghiệp vụ cơ bản** tại màn hình Edit Candidate. 
- Nhóm lỗi `001` và `004` do lỗi nhầm lẫn cấu hình trường nhập liệu thành `disabled`.
- Lỗi `002` do sử dụng sai Control Type (dùng Combobox thay vì Label).

**Đề xuất hướng xử lý:** 
1. Yêu cầu Front-end Developer kiểm tra lại toàn bộ component mapping của màn hình Edit theo đúng bảng REF trong UC08.
2. Phối hợp với Back-end Developer để rà soát lại API Security/Validation (`BUG-ACTUAL-010`) nhằm đảm bảo quy tắc `BR-02` được bảo vệ ở cả 2 tầng (Client-side và Server-side).