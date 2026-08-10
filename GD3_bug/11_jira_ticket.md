Chào team, với vai trò là Senior Product Owner / Scrum Master, tôi đã chuyển đổi toàn bộ 10 báo cáo lỗi (`BUG-ACTUAL-001` đến `BUG-ACTUAL-010`) thành các **Jira Tickets** chuẩn hóa, định dạng rõ ràng, sẵn sàng để đưa trực tiếp vào Product Backlog cho Sprint sắp tới.

Dưới đây là danh sách Jira Tickets hoàn chỉnh:

---

### **1. Jira Ticket: BUG-ACTUAL-001**

* **Jira Issue Type:** Bug
* **Summary:** Trường Phone Number bị khóa chỉ đọc (disabled), không cho phép chỉnh sửa thủ công
* **Priority:** Highest (P1)
* **Labels:** `bug`, `staging`, `candidate-management`, `uc08`
* **Environment:** Staging / Chrome v118 / Windows 11
* **Reporter:** Senior QA Lead
* **Description:**
  Đặc tả yêu cầu trường "Phone number" phải cho phép người dùng chỉnh sửa thủ công (REF 10). Tuy nhiên, trên giao diện thực tế, trường này bị khóa cứng ở trạng thái chỉ đọc (read-only/disabled) làm người dùng không thể cập nhật số điện thoại.
* **Steps to Reproduce:**
  1. Login vào hệ thống bằng tài khoản `admin`.
  2. Truy cập danh sách candidate và chọn bản ghi ID `164` để mở màn hình **Edit Candidate**.
  3. Cố gắng nhấp chuột vào ô nhập liệu "Phone number" và gõ phím.
* **Actual Result:** 
  Trường nhập số điện thoại bị khóa hiển thị dạng disabled/read-only, con trỏ không thể kích hoạt để gõ hay sửa ký tự (do component React bị gán cứng `disabled={true}`).
* **Expected Result:** 
  Trường Phone number phải là ô nhập liệu (Textbox) mở, cho phép người dùng nhập và chỉnh sửa dữ liệu bình thường theo đúng đặc tả UC08 (REF 10).
* **Test Data & Mapping:** 
  * Test Case IDs: `TC_UC08_018`, `TC_UC08_019`, `TC_UC08_020`, `TC_UC08_021`
  * Spec Mapping: UC08 - Section 3 (REF 10)
* **Attachments / Evidence:** `screenshots/execution/screenshot_TC_UC08_018.png`

---

### **2. Jira Ticket: BUG-ACTUAL-002**

* **Jira Issue Type:** Bug
* **Summary:** Trường Status hiển thị dạng dropdown cho phép người dùng can thiệp chỉnh sửa thủ công
* **Priority:** Highest (P1)
* **Labels:** `bug`, `staging`, `candidate-management`, `uc08`, `business-rule`
* **Environment:** Staging / Chrome v118 / Windows 11
* **Reporter:** Senior QA Lead
* **Description:**
  Theo đặc tả, trường "Status" phải hiển thị dạng văn bản tĩnh (Label - read-only) và không cho phép chỉnh sửa thủ công (REF 13, BR-02). Tuy nhiên, giao diện thực tế đang render component Dropdown (`<Select>`), cho phép người dùng thay đổi trạng thái tùy ý.
* **Steps to Reproduce:**
  1. Đăng nhập hệ thống với quyền `admin`.
  2. Mở màn hình **Edit Candidate** của bất kỳ ứng viên nào.
  3. Quan sát trường **Status** và thao tác chọn một giá trị mới từ danh sách thả xuống.
* **Actual Result:** 
  Trường Status hiển thị dạng Dropdown và cho phép user thay đổi trạng thái thành công trên giao diện.
* **Expected Result:** 
  Trường Status phải hiển thị ở dạng nhãn văn bản tĩnh (Label), hoàn toàn không cho phép chỉnh sửa thủ công để bảo vệ tính toàn vẹn luồng tuyển dụng (BR-02, REF 13).
* **Test Data & Mapping:** 
  * Test Case ID: `TC_UC08_009`
  * Spec Mapping: UC08 - Section 3 (REF 13), Business Rules `BR-02`, `BR-03`
* **Attachments / Evidence:** `screenshots/execution/screenshot_TC_UC08_009.png`

---

### **3. Jira Ticket: BUG-ACTUAL-003**

* **Jira Issue Type:** Bug
* **Summary:** Breadcrumb hiển thị sai cấu trúc phân cấp khi truy cập từ màn hình chi tiết ứng viên
* **Priority:** High (P2)
* **Labels:** `bug`, `staging`, `ui`, `candidate-management`, `uc08`
* **Environment:** Staging / Chrome v118 / Windows 11
* **Reporter:** Senior QA Lead
* **Description:**
  Khi người dùng điều hướng vào màn hình Edit từ màn hình chi tiết ứng viên (`Candidate Details`), thanh Breadcrumb hiển thị sai phân cấp, chỉ rút gọn thành `Candidate > Update candidate`.
* **Steps to Reproduce:**
  1. Đăng nhập hệ thống, vào danh sách ứng viên và chọn xem chi tiết một ứng viên bất kỳ.
  2. Click nút **Edit** để chuyển sang màn hình chỉnh sửa.
  3. Quan sát thanh điều hướng Breadcrumb ở phía trên cùng.
* **Actual Result:** 
  Breadcrumb hiển thị: `Candidate > Update candidate`.
* **Expected Result:** 
  Breadcrumb phải phản ánh đúng phân cấp chuẩn theo thiết kế: `Candidate > Candidate Information > View candidate information > Edit candidate information` (REF 2).
* **Test Data & Mapping:** 
  * Test Case ID: `TC_UC08_034`
  * Spec Mapping: UC08 - Section 2 (REF 2)
* **Attachments / Evidence:** `screenshots/execution/screenshot_TC_UC08_034.png`

---

### **4. Jira Ticket: BUG-ACTUAL-004**

* **Jira Issue Type:** Bug
* **Summary:** Trường Email bị khóa chỉ đọc (disabled), không cho phép chỉnh sửa thủ công
* **Priority:** Highest (P1)
* **Labels:** `bug`, `staging`, `candidate-management`, `uc08`
* **Environment:** Staging / Chrome v118 / Windows 11
* **Reporter:** Senior QA Lead
* **Description:**
  Đặc tả yêu cầu trường "Email" phải cho phép người dùng chỉnh sửa thủ công (REF 6). Tuy nhiên, trên giao diện thực tế, trường này bị gán thuộc tính khóa (`disabled`/`readOnly`), ngăn cản việc cập nhật thông tin liên lạc của ứng viên.
* **Steps to Reproduce:**
  1. Login hệ thống với quyền `admin`.
  2. Truy cập màn hình **Edit Candidate** của bản ghi ID `164`.
  3. Thao tác click vào ô nhập liệu của trường **Email** và thử gõ phím.
* **Actual Result:** 
  Trường Email bị vô hiệu hóa (disabled), không cho phép tương tác nhập liệu.
* **Expected Result:** 
  Trường Email phải hiển thị dạng ô nhập liệu (Textbox) mở, cho phép user sửa đổi địa chỉ email hợp lệ.
* **Test Data & Mapping:** 
  * Test Case IDs: `TC_UC08_015`, `TC_UC08_016`, `TC_UC08_017`
  * Spec Mapping: UC08 - Section 3 (REF 6)
* **Attachments / Evidence:** `screenshots/execution/screenshot_TC_UC08_015.png`

---

### **5. Jira Ticket: BUG-ACTUAL-005**

* **Jira Issue Type:** Bug
* **Summary:** Breadcrumb hiển thị sai cấu trúc phân cấp khi truy cập trực tiếp từ màn hình danh sách ứng viên
* **Priority:** High (P2)
* **Labels:** `bug`, `staging`, `ui`, `candidate-management`, `uc08`
* **Environment:** Staging / Chrome v118 / Windows 11
* **Reporter:** Senior QA Lead
* **Description:**
  Khi điều hướng vào màn hình Edit trực tiếp từ trang danh sách (`Candidate List`), cấu trúc Breadcrumb hiển thị không khớp với đặc tả kỹ thuật phân cấp giao diện.
* **Steps to Reproduce:**
  1. Truy cập trang danh sách ứng viên (`Candidate List`).
  2. Click icon/nút Edit trên một bản ghi bất kỳ để vào màn hình chỉnh sửa.
  3. Kiểm tra breadcrumb trên cùng.
* **Actual Result:** 
  Breadcrumb hiển thị sai lệch chuỗi phân cấp điều hướng so với tài liệu REF 2.
* **Expected Result:** 
  Breadcrumb hiển thị chính xác theo đúng cây phân cấp điều hướng từ danh sách đến form chỉnh sửa theo đặc tả (REF 2).
* **Test Data & Mapping:** 
  * Test Case ID: `TC_UC08_036`
  * Spec Mapping: UC08 - Section 2 (REF 2)
* **Attachments / Evidence:** `screenshots/execution/screenshot_TC_UC08_036.png`

---

### **6. Jira Ticket: BUG-ACTUAL-006**

* **Jira Issue Type:** Bug
* **Summary:** Không thể xóa tệp CV hiện tại bằng nút gỡ/xóa file trong chức năng chỉnh sửa
* **Priority:** Highest (P1)
* **Labels:** `bug`, `staging`, `candidate-management`, `uc08`, `file-upload`
* **Environment:** Staging / Chrome v118 / Windows 11
* **Reporter:** Senior QA Lead
* **Description:**
  Chức năng chỉnh sửa có cung cấp nút xóa tệp CV đính kèm cũ, nhưng khi người dùng bấm xóa và submit form, hệ thống không cập nhật trạng thái mất file trên DB mà vẫn giữ nguyên tệp CV cũ.
* **Steps to Reproduce:**
  1. Mở màn hình **Edit Candidate** của một ứng viên đang có sẵn tệp CV đính kèm.
  2. Click nút xóa/gỡ bỏ file CV hiện tại trên giao diện.
  3. Nhấn nút **Submit/Save** để lưu thay đổi.
  4. Mở lại màn hình chi tiết ứng viên đó để kiểm tra.
* **Actual Result:** 
  Tệp CV cũ vẫn tồn tại gắn kèm với hồ sơ ứng viên, yêu cầu xóa file không được ghi nhận vào cơ sở dữ liệu.
* **Expected Result:** 
  Hệ thống phải gỡ bỏ liên kết file CV cũ, cập nhật trạng thái trống (không có CV) trong DB sau khi user xác nhận xóa và lưu form.
* **Test Data & Mapping:** 
  * Test Case ID: `TC_UC08_029`
  * Spec Mapping: UC08 - CV Attachment Management Rule
* **Attachments / Evidence:** `screenshots/execution/screenshot_TC_UC08_029.png`

---

### **7. Jira Ticket: BUG-ACTUAL-007**

* **Jira Issue Type:** Bug
* **Summary:** Hệ thống trả về lỗi 500 (Internal Server Error) khi tải lên tệp CV có dung lượng lớn hơn 5MB
* **Priority:** High (P2)
* **Labels:** `bug`, `staging`, `backend`, `file-upload`, `uc08`, `exception-handling`
* **Environment:** Staging / Chrome v118 / Windows 11
* **Reporter:** Senior QA Lead
* **Description:**
  Thiếu cơ chế kiểm tra kích thước file (Validation) ở phía client/server đối với file đính kèm CV, khiến hệ thống bị crash, trả về HTTP 500 khi upload file > 5MB thay vì hiển thị thông báo lỗi thân thiện.
* **Steps to Reproduce:**
  1. Truy cập màn hình **Edit Candidate**.
  2. Tại trường upload CV, chọn một tệp tài liệu có dung lượng lớn hơn 5MB (ví dụ: 7MB).
  3. Nhấn nút **Submit**.
* **Actual Result:** 
  Giao diện bị treo hoặc chuyển hướng đến trang thông báo lỗi `500 Internal Server Error`.
* **Expected Result:** 
  Hệ thống phải chặn ngay từ tầng Client/Server validation và hiển thị thông báo lỗi rõ ràng (ví dụ: *"Kích thước file không được vượt quá 5MB"*).
* **Test Data & Mapping:** 
  * Test Case ID: `TC_UC08_031`
  * Spec Mapping: UC08 - File Upload Validation Rules
* **Attachments / Evidence:** `screenshots/execution/screenshot_TC_UC08_031.png`

---

### **8. Jira Ticket: BUG-ACTUAL-008**

* **Jira Issue Type:** Bug
* **Summary:** Các phần tử Breadcrumb hiển thị dạng văn bản tĩnh, không thể click để chuyển hướng
* **Priority:** High (P2)
* **Labels:** `bug`, `staging`, `ui`, `candidate-management`, `uc08`
* **Environment:** Staging / Chrome v118 / Windows 11
* **Reporter:** Senior QA Lead
* **Description:**
  Theo đặc tả, các mục trên thanh Breadcrumb phải có khả năng tương tác click để điều hướng nhanh về trang trước đó (REF 2). Thực tế, các mục này chỉ là chữ thuần túy (plain text), không có liên kết.
* **Steps to Reproduce:**
  1. Truy cập màn hình **Edit Candidate**.
  2. Đưa con trỏ chuột vào các từ khóa trên thanh Breadcrumb phía trên (ví dụ: "Candidate").
  3. Thực hiện click chuột trái.
* **Actual Result:** 
  Không có sự kiện điều hướng nào xảy ra, con trỏ chuột không đổi thành dạng bàn tay (pointer).
* **Expected Result:** 
  Các phần tử trên Breadcrumb phải chứa thẻ liên kết (`<a>`), cho phép người dùng click để chuyển hướng ngược lại danh mục cha thành công.
* **Test Data & Mapping:** 
  * Test Case ID: `TC_UC08_035`
  * Spec Mapping: UC08 - Section 2 (REF 2)
* **Attachments / Evidence:** `screenshots/execution/screenshot_TC_UC08_035.png`

---

### **9. Jira Ticket: BUG-ACTUAL-009**

* **Jira Issue Type:** Bug
* **Summary:** Nút Cancel trên trang Edit điều hướng sai luồng về danh sách thay vì trang chi tiết ứng viên
* **Priority:** High (P2)
* **Labels:** `bug`, `staging`, `navigation`, `candidate-management`, `uc08`
* **Environment:** Staging / Chrome v118 / Windows 11
* **Reporter:** Senior QA Lead
* **Description:**
  Khi người dùng điều hướng vào màn hình Edit từ trang Chi tiết (`Candidate Details`), sau đó bấm nút **Cancel**, hệ thống đưa người dùng về trang Danh sách (`Candidate List`) thay vì quay lại trang Chi tiết ứng viên theo REF 22.
* **Steps to Reproduce:**
  1. Mở trang Chi tiết ứng viên (`Candidate Details`).
  2. Click nút **Edit** để chuyển sang form chỉnh sửa.
  3. Nhấn nút **Cancel** trên form chỉnh sửa.
* **Actual Result:** 
  Hệ thống chuyển hướng người dùng về màn hình `Candidate List`.
* **Expected Result:** 
  Hệ thống phải điều hướng người dùng quay trở lại trang `Candidate Details` trước đó theo đúng thiết kế luồng (REF 22).
* **Test Data & Mapping:** 
  * Test Case ID: `TC_UC08_033`
  * Spec Mapping: UC08 - Section 5 (REF 22: Navigation / Cancel button flow)
* **Attachments / Evidence:** `screenshots/execution/screenshot_TC_UC08_033.png`

---

### **10. Jira Ticket: BUG-ACTUAL-010**

* **Jira Issue Type:** Bug
* **Summary:** API Backend chấp nhận cập nhật giá trị Status ứng viên trực tiếp qua HTTP PUT request
* **Priority:** Highest (P1)
* **Labels:** `bug`, `backend`, `api`, `security`, `business-rule`, `uc08`
* **Environment:** Staging / Postman / Backend API
* **Reporter:** Senior QA Lead
* **Description:**
  Backend thiếu tầng kiểm tra logic bảo mật (Business Validation), cho phép API `PUT /api/candidates/{id}` nhận và ghi đè giá trị `status` từ request payload gửi lên, vi phạm quy tắc `BR-02` (Trạng thái chỉ được thay đổi tự động bởi hệ thống).
* **Steps to Reproduce:**
  1. Mở công cụ test API (Postman / cURL).
  2. Gửi một HTTP `PUT` request tới endpoint `/api/candidates/164` kèm theo payload JSON chứa trường `status: "Hired"`.
  3. Kiểm tra response trả về và dữ liệu cập nhật trong Database.
* **Actual Result:** 
  API trả về mã `200 OK` và ghi nhận thành công trạng thái mới của ứng viên vào CSDL mà không có bất kỳ bộ lọc/chặn nào.
* **Expected Result:** 
  Backend phải loại bỏ trường `status` khỏi DTO cập nhật hoặc từ chối request (trả về lỗi `400 Bad Request` hoặc `403 Forbidden`) nếu phát hiện request cố tình chỉnh sửa trường Status thủ công (`BR-02`).
* **Test Data & Mapping:** 
  * Test Case ID: `TC_UC08_011`
  * Spec Mapping: UC08 - Business Rule `BR-02`, `BRL-8-02`
* **Attachments / Evidence:** `screenshots/execution/screenshot_TC_UC08_011.png`