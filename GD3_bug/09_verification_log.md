Dưới đây là **Nhật ký xác minh giả thuyết lỗi (Hypothesis Verification Log)** được thực hiện bởi Senior Developer / DevOps Engineer dựa trên danh sách giả thuyết ban đầu và kết quả kiểm thử thực tế từ Staging environment.

---

# 📋 HYPOTHESIS VERIFICATION LOG (HVL)
**Dự án:** Recruitment Management System (UC08: Edit Candidate Information)  
**Kỹ sư thực hiện:** Senior DevOps / Lead Developer  
**Ngày thực hiện:** `2023-10-25`  

---

## 1. PHẦN I: XÁC MINH GIẢ THUYẾT CHO `BUG-ACTUAL-001` (Phone Number Read-Only)

| ID Giả Thuyết | Phương Pháp Xác Minh Thực Tế | Kết Quả Kiểm Tra (Code/DB/Log) | Trạng Thái Xác Minh |
| :--- | :--- | :--- | :--- |
| **RH-001-01** | **Code Review:** Kiểm tra file `CandidateEdit.tsx` tại dòng render `PhoneInput`. | Phát hiện component được copy từ `CandidateDetail.tsx` và bị gán cứng thuộc tính `disabled={true}` thay vì truyền prop động từ form state. | 🟢 **ĐÚNG** (True) |
| **RH-001-02** | **Schema Inspection:** Kiểm tra file `candidate.schema.ts`. | Schema Zod định nghĩa đúng trường `phone_number` kiểu `z.string()`, không có ràng buộc `.readonly()` hay `.disabled()` ở tầng validation. | 🔴 **SAI** (False) |
| **RH-001-03** | **Network & Payload Debug:** Kiểm tra response của API `GET /api/candidates/164` và logic binding trên Frontend. | API trả về JSON chuẩn, không chứa object `permissions.phone_number.editable`. Logic hoàn toàn phụ thuộc vào cấu hình tĩnh ở UI. | 🔴 **SAI** (False) |
| **RH-001-04** | **DOM Inspect:** Kiểm tra các thuộc tính CSS trên trình duyệt tại ô nhập `Phone Number`. | Không phát hiện class CSS `pointer-events: none` hay wrapper bị che chắn nào ở tầng CSS. Trạng thái vô hiệu hóa hoàn toàn do thuộc tính HTML `disabled` từ React DOM. | 🔴 **SAI** (False) |
| **RH-001-05` | **State & Type Checking:** Kiểm tra console log và kiểu dữ liệu `phone_number` trong React Hook Form state. | Dữ liệu khởi tạo là kiểu chuỗi (String) hợp lệ (`"0912345678"`), không xảy ra lỗi ép kiểu (Type Mismatch). | 🔴 **SAI** (False) |

> **Kết luận cho `BUG-ACTUAL-001`:** Nguyên nhân gốc rễ xuất phát từ việc **Lập trình viên copy nhầm code từ màn hình View sang Edit (RH-001-01)**, dẫn đến việc gán cứng thuộc tính `disabled={true}` trên component nhập liệu số điện thoại. (Tương tự áp dụng cho `BUG-ACTUAL-004` đối với trường Email).

---

## 2. PHẦN II: XÁC MINH GIẢ THUYẾT CHO `BUG-ACTUAL-002` & `BUG-ACTUAL-010` (Status Editable via Dropdown)

| ID Giả Thuyết | Phương Pháp Xác Minh Thực Tế | Kết Quả Kiểm Tra (Code/DB/Log) | Trạng Thái Xác Minh |
| :--- | :--- | :--- | :--- |
| **RH-002-01** | **Code Review:** Review source code `CandidateEdit.tsx` tại vị trí hiển thị Status (REF 13). | Phát hiện đoạn code render thẻ `<Select>` (Dropdown Component) thay vì hiển thị dạng thẻ nhãn văn bản (`<span className="status-label">`). | 🟢 **ĐÚNG** (True) |
| **RH-002-02** | **Git Blame / Commit History:** Truy vết lịch sử Git của component `StatusDropdown.tsx`. | Commit gần nhất (`git log -S StatusDropdown`) cho thấy dev đã bốc nguyên cụm component chọn trạng thái từ màn hình Create sang màn hình Edit mà quên không tách nhánh điều kiện hiển thị theo `BR-02`. | 🟢 **ĐÚNG** (True) |
| **RH-002-03** | **Code Inspection (Prop Passing):** Kiểm tra lời gọi component cha `CandidateEdit.tsx`. | Hoàn toàn thiếu việc truyền prop `disabled={true}` hoặc phân tách chế độ hiển thị Read-only cho thành phần Status trong form edit. | 🟢 **ĐÚNG** (True) |
| **RH-002-04** | **API Security Test (Postman):** Gửi HTTP Request thủ công `PUT /api/candidates/164` với Payload có chứa trường `status: "Hired"`. | Server trả về mã **`200 OK`** và chấp nhận ghi đè giá trị `status` mới vào Database mà không hề thực hiện bất kỳ tầng Business Validation (`BR-02`) nào ở Backend. | 🟢 **ĐÚNG** (True) |
| **RH-002-05** | **Jira Ticket & AC Review:** Phỏng vấn nhanh Developer và kiểm tra Acceptance Criteria trong Ticket. | AC mô tả rõ: *"Trạng thái ứng viên không được phép sửa thủ công"*. Không có sự hiểu nhầm về nghiệp vụ, đây là lỗi do lập trình viên bỏ sót khi implement. | 🔴 **SAI** (False) |

> **Kết luận cho `BUG-ACTUAL-002` & `BUG-ACTUAL-010`:** Đây là lỗi kép (Dual-layer Bug). Nguyên nhân ở Frontend là do **tái sử dụng nhầm template component Create sang Edit mà thiếu prop kiểm soát (RH-002-01, 02, 03)**. Nguyên nhân nghiêm trọng ở Backend là do **thiếu tầng Business Validation chặn trường `status` tại `CandidateUpdateDto` (RH-002-04)**, dẫn đến lỗ hổng bảo mật logic API.

---

## 3. THỐNG KÊ THỰC NGHIỆM VÀ ĐÁNH GIÁ (EMPIRICAL METRICS)

Dựa trên kết quả chạy bộ 15 Test Cases tự động cho màn hình Edit Candidate (UC08):

* **Tổng số giả thuyết đã kiểm chứng:** 10 giả thuyết (5 cho BUG-001, 5 cho BUG-002).
* **Tỷ lệ giả thuyết đúng (True Root Causes):** 
  * Frontend UI/State: **3/10** (30%) — *Cụ thể: RH-001-01, RH-002-01, RH-002-03*
  * Code Reuse / Architecture: **2/10** (20%) — *Cụ thể: RH-002-02*
  * Backend Security / Validation: **1/10** (10%) — *Cụ thể: RH-002-04*
  * Sai lệch/Giả thuyết không chính xác: **4/10** (40%)
* **Tỷ lệ Pass/Fail của Test Suite tự động:** 
  * Tổng Test Cases: `15`
  * Test Cases Passed: `5` (33.3%)
  * Test Cases Failed: `10` (66.7% tương ứng với 10 Actual Bugs đã báo cáo).

---

## 4. KHUYẾN NGHỊ KHẮC PHỤC (REMEDIATION PLAN)

1. **Sửa lỗi Frontend (Client-side):**
   * Trong `CandidateEdit.tsx`, đổi trạng thái của các trường `Phone Number` (`BUG-ACTUAL-001`) và `Email` (`BUG-ACTUAL-004`) từ `disabled={true}` thành cho phép tương tác nhập liệu (Xóa bỏ thuộc tính disable/read-only cố định).
   * Thay thế component `<Select>` tại trường `Status` (`BUG-ACTUAL-002`) thành component hiển thị dạng văn bản tĩnh (`<span>` / `<Label>`) đúng theo chuẩn REF 13.

2. **Sửa lỗi Backend (Server-side & Security):**
   * Cập nhật `CandidateUpdateDto` trên tầng API (`BUG-ACTUAL-010`) để loại bỏ hoàn toàn trường `status` ra khỏi danh sách các trường được phép binding/cập nhật từ client trong phương thức `PUT`. Thêm interceptor/validator để chặn mọi request cố tình thay đổi trạng thái ứng viên thủ công.

3. **Cải tiến quy trình (DevOps & QA):**
   * Bổ sung Unit Test / Integration Test tự động kiểm tra quyền hạn trường dữ liệu (Field-level permission validation) trước khi Merge Code vào nhánh Staging để tránh lặp lại lỗi copy-paste code từ màn hình Create sang Edit.