Dưới đây là phân tích chi tiết từ góc độ Senior Test Analyst chuyên định hướng Risk-Based Testing cho Use Case **UC08: Edit Candidate Information**.

---

### PHẦN A: Business Rules Inventory

| ID | Loại | Mô tả | Trace về step/AC nào |
| :--- | :--- | :--- | :--- |
| **BR-01** | Validation | Người dùng phải điền tất cả các trường bắt buộc (`*`). Nếu không, hiển thị thông báo lỗi `ME002`: *"Required field"*. | BRL-8-01 / REF (Full name, Email, Gender, Position, Skills, Recruiter, Highest level) / REF 21 |
| **BR-02** | Constraint | Trạng thái (Status) không cho phép người dùng chỉnh sửa thủ công. Hệ thống tự động thay đổi trạng thái dựa trên lịch phỏng vấn hoặc offer (`BRL-5-05` trong `UC05`). | BRL-8-02 / REF 13 / Mock-up (Dấu `*` mâu thuẫn điểm mơ hồ #1) |
| **BR-03** | Functional | Khi người dùng click nút "Submit", hệ thống tiến hành cập nhật thông tin ứng viên và điều hướng về màn hình danh sách ứng viên (Candidate list) kèm theo thông báo thành công `ME014`: *"Change has been successfully updated"*. | REF 21 (Succeeded) |
| **BR-04** | Validation | Nếu quá trình cập nhật thông tin thất bại (lỗi hệ thống/database), hệ thống hiển thị thông báo lỗi `ME013`: *"Failed to update change"* và giữ nguyên màn hình edit. | REF 21 (Failed) / Điểm mơ hồ #5 |
| **BR-05** | Functional | Khi người dùng click nút "Cancel", hệ thống hủy bỏ mọi thay đổi và quay lại màn hình trước đó (có thể là màn hình danh sách hoặc màn hình chi tiết ứng viên tùy theo luồng điều hướng). | REF 22 / Basic Flow & Alternative Flow |
| **BR-06** | Dependency | Breadcrumb (Tên phân hệ con) hiển thị động: "Candidate list" nếu đi từ danh sách, hoặc "View Candidate information" nếu đi từ màn hình chi tiết. | REF 2 (Basic Flow vs. Alternative Flow) |
| **BR-07** | Functional | Nút "Assign me" [SUY LUAN]: Khi Recruiter/Manager click vào, hệ thống tự động gán tên tài khoản đang đăng nhập vào trường "Recruiter". | REF 19 / Mock-up screen |
| **BR-08** | Constraint [SUY LUAN] | Định dạng dữ liệu đầu vào phải hợp lệ (Ví dụ: Email đúng format `xxx@xxx.xx`, Phone number chỉ chứa số, D.O.B đúng định dạng ngày tháng). | REF 6, 8, 10 |

---

### PHẦN B: Risk-Based Testing Assessment

| Thành phần / BR / Trường dữ liệu | Likelihood (Khả năng lỗi) | Impact (Mức nghiêm trọng) | Risk Level | Lý do đánh giá (Risk Rationale) |
| :--- | :--- | :--- | :--- | :--- |
| **Validation bắt buộc (BR-01) & Mâu thuẫn mã lỗi ME002 vs ME013 (Điểm mơ hồ #5)** | High | High | **High** | Likelihood cao do tài liệu mâu thuẫn giữa BRL-8-01 (ME002) và REF 21 (ME013), dev dễ code nhầm lẫn message. Impact cao vì ảnh hưởng trực tiếp đến trải nghiệm người dùng và tính toàn vẹn dữ liệu đầu vào. |
| **Trường Status (BR-02 & Điểm mơ hồ #1)** | Medium | High | **High** | Mock-up hiển thị là Combo-box có dấu `*` (cho phép chọn/bắt buộc), nhưng bảng mô tả REF 13 lại nói là Label (chỉ đọc). Sự bất nhất trong spec khiến dev dễ implement sai quyền chỉnh sửa của user đối với dữ liệu quan trọng như Status ứng viên. |
| **Chức năng "Assign me" (BR-07 & Điểm mơ hồ #2)** | High | Medium | **Medium** | Likelihood rất cao vì mô tả tài liệu cực kỳ mơ hồ (*"Display data entered by user, allow to edit"* cho một nút bấm). Dev dễ suy diễn sai logic gán user hiện tại. Impact trung bình vì chỉ ảnh hưởng đến việc phân công Recruiter phụ trách. |
| **Trường Skills (Tag input / Multi-select) (Điểm mơ hồ #6)** | High | Medium | **Medium** | Likelihood cao do tài liệu gọi là Combo-box nhưng mockup lại hiển thị dạng Tag có nút `[x]` để xóa. Cơ chế xử lý mảng dữ liệu (Array/JSON) khi submit dễ phát sinh lỗi hiển thị hoặc lỗi lưu database. |
| **Luồng Submit & Điều hướng (BR-03, BR-04)** | Medium | High | **High** | Likelihood trung bình vì đây là tính năng CRUD chuẩn. Impact cao vì nếu lưu sai dữ liệu hoặc mất kết nối mà không catch đúng lỗi `ME013`, hệ thống sẽ gây hỏng dữ liệu (data corruption) của ứng viên. |
| **Luồng Cancel & Hủy thay đổi (BR-05)** | Low | Low | **Low** | Likelihood thấp vì tính năng hủy đơn giản. Impact thấp vì không làm thay đổi hay mất mát dữ liệu thực tế trên Database. |
| **Định dạng dữ liệu (Email, Phone, D.O.B) (BR-08)** | Medium | Medium | **Medium** | Likelihood trung bình do form có nhiều trường nhập liệu tự do nhưng thiếu đặc tả Validation Rules chi tiết cho từng định dạng. Impact trung bình vì dữ liệu sai format có thể làm gián đoạn các tính năng liên quan sau này (như gửi email tự động). |
| **Breadcrumb & Điều hướng linh hoạt (BR-06)** | Low | Low | **Low** | Likelihood thấp do chỉ là hiển thị giao diện UI đơn thuần. Impact thấp, không ảnh hưởng đến logic nghiệp vụ cốt lõi của ứng viên. |