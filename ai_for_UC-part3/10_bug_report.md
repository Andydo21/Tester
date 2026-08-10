Dưới đây là Báo cáo lỗi chính thức (Bug Report) tuân thủ nghiêm ngặt định dạng chuẩn, được chuyển đổi từ toàn bộ 10 lỗi thực tế đã xác minh (`BUG-ACTUAL-001` đến `BUG-ACTUAL-010`).

---

### **1. BUG-ACTUAL-001**

* **Mã lỗi (Bug ID):** `BUG-ACTUAL-001`
* **Tiêu đề (Title):** Trường Phone Number bị khóa chỉ đọc (disabled), không cho phép chỉnh sửa thủ công
* **Mức độ nghiêm trọng (Severity):** `Major`
* **Mức độ ưu tiên (Priority):** `P1`
* **Môi trường (Environment):** Staging / Chrome v118 / Windows 11
* **Tác giả (Author / QA Lead):** Senior QA Lead
* **Mô tả ngắn (Description):** Đặc tả yêu cầu trường "Phone number" phải cho phép người dùng chỉnh sửa thủ công (REF 10). Tuy nhiên, trên giao diện thực tế, trường này bị khóa cứng ở trạng thái chỉ đọc (read-only/disabled) làm người dùng không thể cập nhật số điện thoại.
* **Các bước tái lập (Steps to Reproduce):**
  1. Login vào hệ thống bằng tài khoản `admin`.
  2. Truy cập danh sách candidate và chọn bản ghi ID `164` để mở màn hình **Edit Candidate**.
  3. Cố gắng nhấp chuột vào ô nhập liệu "Phone number" và gõ phím.
* **Kết quả thực tế (Actual Result):** Trường nhập số điện thoại bị khóa hiển thị dạng disabled/read-only, con trỏ không thể kích hoạt để gõ hay sửa ký tự (do component React bị gán cứng `disabled={true}`).
* **Kết quả mong đợi (Expected Result):** Trường Phone number phải là ô nhập liệu (Textbox) mở, cho phép người dùng nhập và chỉnh sửa dữ liệu bình thường theo đúng đặc tả UC08 (REF 10).
* **Dữ liệu kiểm thử liên quan (Test Data / Mapping):** 
  * Test Case IDs: `TC_UC08_018`, `TC_UC08_019`, `TC_UC08_020`, `TC_UC08_021`
  * Spec Mapping: UC08 - Section 3 (REF 10)
* **Bằng chứng (Evidence):** `screenshots/execution/screenshot_TC_UC08_018.png`

---

### **2. BUG-ACTUAL-002**

* **Mã lỗi (Bug ID):** `BUG-ACTUAL-002`
* **Tiêu đề (Title):** Trường Status hiển thị dạng dropdown cho phép người dùng can thiệp chỉnh sửa thủ công
* **Mức độ nghiêm trọng (Severity):** `Major`
* **Mức độ ưu tiên (Priority):** `P1`
* **Môi trường (Environment):** Staging / Chrome v118 / Windows 11
* **Tác giả (Author / QA Lead):** Senior QA Lead
* **Mô tả ngắn (Description):** Theo đặc tả, trường "Status" phải hiển thị dạng văn bản tĩnh (Label - read-only) và không cho phép chỉnh sửa thủ công (REF 13, BR-02). Tuy nhiên, giao diện thực tế đang render component Dropdown (`<Select>`), cho phép người dùng thay đổi trạng thái tùy ý.
* **Các bước tái lập (Steps to Reproduce):**
  1. Đăng nhập hệ thống với quyền `admin`.
  2. Mở màn hình **Edit Candidate** của bất kỳ ứng viên nào.
  3. Quan sát trường **Status** và thao tác chọn một giá trị mới từ danh sách thả xuống.
* **Kết quả thực tế (Actual Result):** Trường Status hiển thị dạng Dropdown và cho phép user thay đổi trạng thái thành công trên giao diện.
* **Kết quả mong đợi (Expected Result):** Trường Status phải hiển thị ở dạng nhãn văn bản tĩnh (Label), hoàn toàn không cho phép chỉnh sửa thủ công để bảo vệ tính toàn vẹn luồng tuyển dụng (BR-02, REF 13).
* **Dữ liệu kiểm thử liên quan (Test Data / Mapping):** 
  * Test Case ID: `TC_UC08_009`
  * Spec Mapping: UC08 - Section 3 (REF 13), Business Rules `BR-02`, `BR-03`
* **Bằng chứng (Evidence):** `screenshots/execution/screenshot_TC_UC08_009.png`

---

### **3. BUG-ACTUAL-003**

* **Mã lỗi (Bug ID):** `BUG-ACTUAL-003`
* **Tiêu đề (Title):** Breadcrumb hiển thị sai cấu trúc phân cấp khi truy cập từ màn hình chi tiết ứng viên
* **Mức độ nghiêm trọng (Severity):** `Minor`
* **Mức độ ưu tiên (Priority):** `P2`
* **Môi trường (Environment):** Staging / Chrome v118 / Windows 11
* **Tác giả (Author / QA Lead):** Senior QA Lead
* **Mô tả ngắn (Description):** Khi người dùng điều hướng vào màn hình Edit từ màn hình chi tiết ứng viên (`Candidate Details`), thanh Breadcrumb hiển thị sai phân cấp, chỉ rút gọn thành `Candidate > Update candidate`.
* **Các bước tái lập (Steps to Reproduce):**
  1. Đăng nhập hệ thống, vào danh sách ứng viên và chọn xem chi tiết một ứng viên bất kỳ.
  2. Click nút **Edit** để chuyển sang màn hình chỉnh sửa.
  3. Quan sát thanh điều hướng Breadcrumb ở phía trên cùng.
* **Kết quả thực tế (Actual Result):** Breadcrumb hiển thị: `Candidate > Update candidate`.
* **Kết quả mong đợi (Expected Result):** Breadcrumb phải phản ánh đúng phân cấp chuẩn theo thiết kế: `Candidate > Candidate Information > View candidate information > Edit candidate information` (REF 2).
* **Dữ liệu kiểm thử liên quan (Test Data / Mapping):** 
  * Test Case ID: `TC_UC08_034`
  * Spec Mapping: UC08 - Section 2 (REF 2)
* **Bằng chứng (Evidence):** `screenshots/execution/screenshot_TC_UC08_034.png`

---

### **4. BUG-ACTUAL-004**

* **Mã lỗi (Bug ID):** `BUG-ACTUAL-004`
* **Tiêu đề (Title):** Trường Email bị khóa chỉ đọc (disabled), không cho phép chỉnh sửa thủ công
* **Mức độ nghiêm trọng (Severity):** `Major`
* **Mức độ ưu tiên (Priority):** `P1`
* **Môi trường (Environment):** Staging / Chrome v118 / Windows 11
* **Tác giả (Author / QA Lead):** Senior QA Lead
* **Mô tả ngắn (Description):** Đặc tả yêu cầu trường "Email" phải cho phép người dùng chỉnh sửa thủ công (REF 6). Tuy nhiên, trên giao diện thực tế, trường này bị gán thuộc tính khóa (`disabled`/`readOnly`), ngăn cản việc cập nhật thông tin liên lạc của ứng viên.
* **Các bước tái lập (Steps to Reproduce):**
  1. Login hệ thống với quyền `admin`.
  2. Truy cập màn hình **Edit Candidate** của bản ghi ID `164`.
  3. Thao tác click vào ô nhập liệu của trường **Email** và thử gõ phím.
* **Kết quả thực tế (Actual Result):** Trường Email bị vô hiệu hóa (disabled), không cho phép tương tác nhập liệu.
* **Kết quả mong đợi (Expected Result):** Trường Email phải hiển thị dạng ô nhập liệu (Textbox) mở, cho phép user sửa đổi địa chỉ email hợp lệ.
* **Dữ liệu kiểm thử liên quan (Test Data / Mapping):** 
  * Test Case IDs: `TC_UC08_015`, `TC_UC08_016`, `TC_UC08_017`
  * Spec Mapping: UC08 - Section 3 (REF 6)
* **Bằng chứng (Evidence):** `screenshots/execution/screenshot_TC_UC08_015.png`

---

### **5. BUG-ACTUAL-005**

* **Mã lỗi (Bug ID):** `BUG-ACTUAL-005`
* **Tiêu đề (Title):** Breadcrumb hiển thị sai cấu trúc phân cấp khi truy cập trực tiếp từ màn hình danh sách ứng viên
* **Mức độ nghiêm trọng (Severity):** `Minor`
* **Mức độ ưu tiên (Priority):** `P2`
* **Môi trường (Environment):** Staging / Chrome v118 / Windows 11
* **Tác giả (Author / QA Lead):** Senior QA Lead
* **Mô tả ngắn (Description):** Khi điều hướng vào màn hình Edit trực tiếp từ trang danh sách (`Candidate List`), cấu trúc Breadcrumb hiển thị không khớp với đặc tả kỹ thuật phân cấp giao diện.
* **Các bước tái lập (Steps to Reproduce):**
  1. Truy cập trang danh sách ứng viên (`Candidate List`).
  2. Click icon/nút Edit trên một bản ghi bất kỳ để vào màn hình chỉnh sửa.
  3. Kiểm tra breadcrumb trên cùng.
* **Kết quả thực tế (Actual Result):** Breadcrumb hiển thị sai lệch chuỗi phân cấp điều hướng so với tài liệu REF 2.
* **Kết quả mong đợi (Expected Result):** Breadcrumb hiển thị chính xác theo đúng cây phân cấp điều hướng từ danh sách đến form chỉnh sửa theo đặc tả (REF 2).
* **Dữ liệu kiểm thử liên quan (Test Data / Mapping):** 
  * Test Case ID: `TC_UC08_036`
  * Spec Mapping: UC08 - Section 2 (REF 2)
* **Bằng chứng (Evidence):** `screenshots/execution/screenshot_TC_UC08_036.png`

---

### **6. BUG-ACTUAL-006**

* **Mã lỗi (Bug ID):** `BUG-ACTUAL-006`
* **Tiêu đề (Title):** Không thể xóa tệp CV hiện tại bằng nút gỡ/xóa file trong chức năng chỉnh sửa
* **Mức độ nghiêm trọng (Severity):** `Major`
* **Mức độ ưu tiên (Priority):** `P1`
* **Môi trường (Environment):** Staging / Chrome v118 / Windows 11
* **Tác giả (Author / QA Lead):** Senior QA Lead
* **Mô tả ngắn (Description):** Chức năng chỉnh sửa có cung cấp nút xóa tệp CV đính kèm cũ, nhưng khi người dùng bấm xóa và submit form, hệ thống không cập nhật trạng thái mất file trên DB mà vẫn giữ nguyên tệp CV cũ.
* **Các bước tái lập (Steps to Reproduce):**
  1. Mở màn hình **Edit Candidate** của một ứng viên đang có sẵn tệp CV đính kèm.
  2. Click nút xóa/gỡ bỏ file CV hiện tại trên giao diện.
  3. Nhấn nút **Submit/Save** để lưu thay đổi.
  4. Mở lại màn hình chi tiết ứng viên đó để kiểm tra.
* **Kết quả thực tế (Actual Result):** Tệp CV cũ vẫn tồn tại gắn kèm với hồ sơ ứng viên, yêu cầu xóa file không được ghi nhận vào cơ sở dữ liệu.
* **Kết quả mong đợi (Expected Result):** Hệ thống phải gỡ bỏ liên kết file CV cũ, cập nhật trạng thái trống (không có CV) trong DB sau khi user xác nhận xóa và lưu form.
* **Dữ liệu kiểm thử liên quan (Test Data / Mapping):** 
  * Test Case ID: `TC_UC08_029`
  * Spec Mapping: UC08 - CV Attachment Management Rule
* **Bằng chứng (Evidence):** `screenshots/execution/screenshot_TC_UC08_029.png`

---

### **7. BUG-ACTUAL-007**

* **Mã lỗi (Bug ID):** `BUG-ACTUAL-007`
* **Tiêu đề (Title):** Hệ thống trả về lỗi 500 (Internal Server Error) khi tải lên tệp CV có dung lượng lớn hơn 5MB
* **Mức độ nghiêm trọng (Severity):** `Major`
* **Mức độ ưu tiên (Priority):** `P2`
* **Môi trường (Environment):** Staging / Chrome v118 / Windows 11
* **Tác giả (Author / QA Lead):** Senior QA Lead
* **Mô tả ngắn (Description):** Thiếu cơ chế kiểm tra kích thước file (Validation) ở phía client/server đối với file đính kèm CV, khiến hệ thống bị crash, trả về HTTP 500 khi upload file > 5MB thay vì hiển thị thông báo lỗi thân thiện.
* **Các bước tái lập (Steps to Reproduce):**
  1. Truy cập màn hình **Edit Candidate**.
  2. Tại trường upload CV, chọn một tệp tài liệu có dung lượng lớn hơn 5MB (ví dụ: 7MB).
  3. Nhấn nút **Submit**.
* **Kết quả thực tế (Actual Result):** Giao diện bị treo hoặc chuyển hướng đến trang thông báo lỗi `500 Internal Server Error`.
* **Kết quả mong đợi (Expected Result):** Hệ thống phải chặn ngay từ tầng Client/Server validation và hiển thị thông báo lỗi rõ ràng (ví dụ: *"Kích thước file không được vượt quá 5MB"*).
* **Dữ liệu kiểm thử liên quan (Test Data / Mapping):** 
  * Test Case ID: `TC_UC08_031`
  * Spec Mapping: UC08 - File Upload Validation Rules
* **Bằng chứng (Evidence):** `screenshots/execution/screenshot_TC_UC08_031.png`

---

### **8. BUG-ACTUAL-008**

* **Mã lỗi (Bug ID):** `BUG-ACTUAL-008`
* **Tiêu đề (Title):** Các phần tử Breadcrumb hiển thị dạng văn bản tĩnh, không thể click để chuyển hướng
* **Mức độ nghiêm trọng (Severity):** `Minor`
* **Mức độ ưu tiên (Priority):** `P2`
* **Môi trường (Environment):** Staging / Chrome v118 / Windows 11
* **Tác giả (Author / QA Lead):** Senior QA Lead
* **Mô tả ngắn (Description):** Theo đặc tả, các mục trên thanh Breadcrumb phải có khả năng tương tác click để điều hướng nhanh về trang trước đó (REF 2). Thực tế, các mục này chỉ là chữ thuần túy (plain text), không có liên kết.
* **Các bước tái lập (Steps to Reproduce):**
  1. Truy cập màn hình **Edit Candidate**.
  2. Đưa con trỏ chuột vào các từ khóa trên thanh Breadcrumb phía trên (ví dụ: "Candidate").
  3. Thực hiện click chuột trái.
* **Kết quả thực tế (Actual Result):** Không có sự kiện điều hướng nào xảy ra, con trỏ chuột không đổi thành dạng bàn tay (pointer).
* **Kết quả mong đợi (Expected Result):** Các phần tử trên Breadcrumb phải chứa thẻ liên kết (`<a>`), cho phép người dùng click để chuyển hướng ngược lại danh mục cha thành công.
* **Dữ liệu kiểm thử liên quan (Test Data / Mapping):** 
  * Test Case ID: `TC_UC08_035`
  * Spec Mapping: UC08 - Section 2 (REF 2)
* **Bằng chứng (Evidence):** `screenshots/execution/screenshot_TC_UC08_035.png`

---

### **9. BUG-ACTUAL-009**

* **Mã lỗi (Bug ID):** `BUG-ACTUAL-009`
* **Tiêu đề (Title):** Nút Cancel trên trang Edit điều hướng sai luồng về danh sách thay vì trang chi tiết ứng viên
* **Mức độ nghiêm trọng (Severity):** `Medium`
* **Mức độ ưu tiên (Priority):** `P2`
* **Môi trường (Environment):** Staging / Chrome v118 / Windows 11
* **Tác giả (Author / QA Lead):** Senior QA Lead
* **Mô tả ngắn (Description):** Khi người dùng điều hướng vào màn hình Edit từ trang Chi tiết (`Candidate Details`), sau đó bấm nút **Cancel**, hệ thống đưa người dùng về trang Danh sách (`Candidate List`) thay vì quay lại trang Chi tiết ứng viên theo REF 22.
* **Các bước tái lập (Steps to Reproduce):**
  1. Mở trang Chi tiết ứng viên (`Candidate Details`).
  2. Click nút **Edit** để chuyển sang form chỉnh sửa.
  3. Nhấn nút **Cancel** trên form chỉnh sửa.
* **Kết quả thực tế (Actual Result):** Hệ thống chuyển hướng người dùng về màn hình `Candidate List`.
* **Kết quả mong đợi (Expected Result):** Hệ thống phải điều hướng người dùng quay trở lại trang `Candidate Details` trước đó theo đúng thiết kế luồng (REF 22).
* **Dữ liệu kiểm thử liên quan (Test Data / Mapping):** 
  * Test Case ID: `TC_UC08_033`
  * Spec Mapping: UC08 - Section 5 (REF 22: Navigation / Cancel button flow)
* **Bằng chứng (Evidence):** `screenshots/execution/screenshot_TC_UC08_033.png`

---

### **10. BUG-ACTUAL-010**

* **Mã lỗi (Bug ID):** `BUG-ACTUAL-010`
* **Tiêu đề (Title):** API Backend chấp nhận cập nhật giá trị Status ứng viên trực tiếp qua HTTP PUT request
* **Mức độ nghiêm trọng (Severity):** `Major`
* **Mức độ ưu tiên (Priority):** `P1`
* **Môi trường (Environment):** Staging / Postman / Backend API
* **Tác giả (Author / QA Lead):** Senior QA Lead
* **Mô tả ngắn (Description):** Backend thiếu tầng kiểm tra logic bảo mật (Business Validation), cho phép API `PUT /api/candidates/{id}` nhận và ghi đè giá trị `status` từ request payload gửi lên, vi phạm quy tắc `BR-02` (Trạng thái chỉ được thay đổi tự động bởi hệ thống).
* **Các bước tái lập (Steps to Reproduce):**
  1. Mở công cụ test API (Postman / cURL).
  2. Gửi một HTTP `PUT` request tới endpoint `/api/candidates/164` kèm theo payload JSON chứa trường `status: "Hired"`.
  3. Kiểm tra response trả về và dữ liệu cập nhật trong Database.
* **Kết quả thực tế (Actual Result):** API trả về mã `200 OK` và ghi nhận thành công trạng thái mới của ứng viên vào CSDL mà không có bất kỳ bộ lọc/chặn nào.
* **Kết quả mong đợi (Expected Result):** Backend phải loại bỏ trường `status` khỏi DTO cập nhật hoặc từ chối request (trả về lỗi `400 Bad Request` hoặc `403 Forbidden`) nếu phát hiện request cố tình chỉnh sửa trường Status thủ công (`BR-02`).
* **Dữ liệu kiểm thử liên quan (Test Data / Mapping):** 
  * Test Case ID: `TC_UC08_011`
  * Spec Mapping: UC08 - Business Rule `BR-02`, `BRL-8-02`
* **Bằng chứng (Evidence):** `screenshots/execution/screenshot_TC_UC08_011.png`