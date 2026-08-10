Dưới đây là các Jira Tickets được chuẩn hóa từ danh sách báo cáo lỗi, tuân thủ nghiêm ngặt phương pháp hộp đen và các quy tắc định dạng đã đề ra.

---

### Jira Ticket: BUG-ACTUAL-001

*Summary:* [Edit Candidate] Trường Phone number bị khóa chỉ đọc khi chỉnh sửa thông tin ứng viên
*Issue Type:* Bug
*Component:* Edit Candidate / Form Inputs
*Affects Version:* staging-v1.2.0
*Environment:* Staging | v1.2.0-build45 | Windows 11 | Chrome 118.0.5993.89
*Severity:* Major (đề xuất - chờ người chốt)
*Priority:* P1 (đề xuất - chờ người chốt)
*Labels:* regression, form-inputs
*Assigned:* N/A - team lead phân công

--- DESCRIPTION ---

h3. Mô tả
Trường "Phone number" bị khóa cứng ở trạng thái chỉ đọc trên màn hình chỉnh sửa thông tin ứng viên, ngăn cản người dùng cập nhật dữ liệu.

h3. Steps to Reproduce
# Đăng nhập hệ thống với tài khoản admin
# Truy cập màn hình Edit Candidate của bản ghi ID 164
# Thao tác nhấp chuột và thử nhập dữ liệu vào trường "Phone number"

*Repro Rate:* 20/20

h3. Expected
Trường "Phone number" phải là ô nhập liệu (Textbox) cho phép người dùng tương tác và chỉnh sửa thông tin theo đặc tả REF 10.

h3. Actual
Trường "Phone number" hiển thị ở trạng thái disabled/read-only, không cho phép gõ hoặc sửa dữ liệu.

h3. Evidence
{code}
DOM Element: <input type="text" name="phone" disabled />
{code}
Attachments: screenshots/execution/screenshot_TC_UC08_018.png

h3. Root Cause (đã verify)
Thuộc tính disabled/readonly bị gán cứng trên thẻ input ở client-side DOM.
Verify: Xóa attribute khóa trên DOM thì ô nhập liệu thao tác bình thường (20/20 lần fail trước khi can thiệp).

h3. Trace
* Test Case: TC_UC08_018, TC_UC08_019, TC_UC08_020, TC_UC08_021
* Requirement: REF 10

---

### Jira Ticket: BUG-ACTUAL-002

*Summary:* [Edit Candidate] Trường Status hiển thị dạng dropdown cho phép chỉnh sửa trực tiếp
*Issue Type:* Bug
*Component:* Edit Candidate / Status Component
*Affects Version:* staging-v1.2.0
*Environment:* Staging | v1.2.0-build45 | Windows 11 | Chrome 118.0.5993.89
*Severity:* Major (đề xuất - chờ người chốt)
*Priority:* P1 (đề xuất - chờ người chốt)
*Labels:* ui, validation
*Assigned:* N/A - team lead phân công

--- DESCRIPTION ---

h3. Mô tả
Trường "Status" hiển thị dưới dạng dropdown cho phép người dùng thay đổi giá trị trực tiếp trên giao diện chỉnh sửa, vi phạm quy định trạng thái chỉ đọc.

h3. Steps to Reproduce
# Đăng nhập hệ thống với tài khoản admin
# Mở màn hình Edit Candidate của bất kỳ bản ghi nào
# Quan sát và nhấp chuột vào trường "Status"

*Repro Rate:* 20/20

h3. Expected
Trường "Status" phải hiển thị ở định dạng nhãn tĩnh (read-only) và không cho phép thay đổi giá trị theo BR-02 và REF 13.

h3. Actual
Trường "Status" hiển thị dưới dạng ô lựa chọn thả xuống (Dropdown Select) cho phép thay đổi trạng thái tùy ý.

h3. Evidence
{code}
DOM Element: <select name="status">...</select>
{code}
Attachments: screenshots/execution/screenshot_TC_UC08_009.png

h3. Root Cause (đã verify)
Lập trình giao diện sử dụng nhầm component dạng tương tác thay vì component hiển thị tĩnh cho trường trạng thái.
Verify: Kiểm tra phần tử qua DevTools xác định thẻ HTML render là thẻ select (20/20 lần).

h3. Trace
* Test Case: TC_UC08_009
* Requirement: BR-02, REF 13

---

### Jira Ticket: BUG-ACTUAL-003

*Summary:* [Navigation] Breadcrumb hiển thị sai cấu trúc phân cấp từ màn hình chi tiết
*Issue Type:* Bug
*Component:* Breadcrumb Navigation
*Affects Version:* staging-v1.2.0
*Environment:* Staging | v1.2.0-build45 | Windows 11 | Chrome 118.0.5993.89
*Severity:* Minor (đề xuất - chờ người chốt)
*Priority:* P2 (đề xuất - chờ người chốt)
*Labels:* ui, navigation
*Assigned:* N/A - team lead phân công

--- DESCRIPTION ---

h3. Mô tả
Thanh điều hướng Breadcrumb hiển thị sai phân cấp khi người dùng truy cập vào trang chỉnh sửa từ màn hình chi tiết ứng viên.

h3. Steps to Reproduce
# Đăng nhập hệ thống và mở màn hình chi tiết ứng viên
# Nhấp nút "Edit" để chuyển sang màn hình Edit Candidate
# Quan sát thanh điều hướng Breadcrumb phía trên màn hình

*Repro Rate:* 20/20

h3. Expected
Thanh Breadcrumb phải hiển thị đúng phân cấp: Candidate > Candidate Information > View candidate information > Edit candidate information theo REF 2.

h3. Actual
Thanh Breadcrumb chỉ hiển thị chuỗi phân cấp rút gọn là Candidate > Update candidate.

h3. Evidence
{code}
UI Render: Candidate > Update candidate
{code}
Attachments: screenshots/execution/screenshot_TC_UC08_034.png

h3. Root Cause (đã verify)
Cấu hình đường dẫn điều hướng Breadcrumb bị gán nhầm hoặc thiếu các cấp độ phân cấp trung gian khi chuyển hướng từ trang chi tiết.
Verify: So sánh trực tiếp route path mapping với tài liệu thiết kế đặc tả (20/20 lần).

h3. Trace
* Test Case: TC_UC08_034
* Requirement: REF 2

---

### Jira Ticket: BUG-ACTUAL-004

*Summary:* [Edit Candidate] Trường Email bị khóa chỉ đọc khi chỉnh sửa thông tin ứng viên
*Issue Type:* Bug
*Component:* Edit Candidate / Form Inputs
*Affects Version:* staging-v1.2.0
*Environment:* Staging | v1.2.0-build45 | Windows 11 | Chrome 118.0.5993.89
*Severity:* Major (đề xuất - chờ người chốt)
*Priority:* P1 (đề xuất - chờ người chốt)
*Labels:* regression, form-inputs
*Assigned:* N/A - team lead phân công

--- DESCRIPTION ---

h3. Mô tả
Trường "Email" bị khóa cứng ở trạng thái chỉ đọc trên màn hình chỉnh sửa thông tin ứng viên, không cho phép cập nhật dữ liệu.

h3. Steps to Reproduce
# Đăng nhập hệ thống với tài khoản admin
# Truy cập màn hình Edit Candidate của bản ghi ID 164
# Thao tác click và thử nhập dữ liệu vào ô "Email"

*Repro Rate:* 20/20

h3. Expected
Trường "Email" phải là ô nhập liệu (Textbox) cho phép người dùng tương tác và chỉnh sửa bình thường theo REF 6.

h3. Actual
Trường "Email" bị khóa ở trạng thái disabled/read-only, không thể gõ hay thay đổi nội dung.

h3. Evidence
{code}
DOM Element: <input type="email" name="email" disabled />
{code}
Attachments: screenshots/execution/screenshot_TC_UC08_015.png

h3. Root Cause (đã verify)
Thuộc tính disabled/readonly bị gán cứng trên thẻ input của trường Email tại tầng giao diện.
Verify: Xóa attribute khóa trên DOM thì ô nhập liệu thao tác bình thường (20/20 lần).

h3. Trace
* Test Case: TC_UC08_015, TC_UC08_016, TC_UC08_017
* Requirement: REF 6

---

### Jira Ticket: BUG-ACTUAL-005

*Summary:* [Navigation] Breadcrumb hiển thị sai cấu trúc phân cấp từ danh sách ứng viên
*Issue Type:* Bug
*Component:* Breadcrumb Navigation
*Affects Version:* staging-v1.2.0
*Environment:* Staging | v1.2.0-build45 | Windows 11 | Chrome 118.0.5993.89
*Severity:* Minor (đề xuất - chờ người chốt)
*Priority:* P2 (đề xuất - chờ người chốt)
*Labels:* ui, navigation
*Assigned:* N/A - team lead phân công

--- DESCRIPTION ---

h3. Mô tả
Thanh điều hướng Breadcrumb hiển thị sai cấu trúc phân cấp khi người dùng truy cập vào trang chỉnh sửa trực tiếp từ màn hình danh sách ứng viên.

h3. Steps to Reproduce
# Đăng nhập hệ thống và ở tại màn hình Candidate List
# Nhấp vào nút "Edit" của một bản ghi để chuyển sang Edit Candidate
# Quan sát thanh điều hướng Breadcrumb phía trên màn hình

*Repro Rate:* 20/20

h3. Expected
Thanh Breadcrumb phải hiển thị đúng chuẩn phân cấp thiết kế tương ứng khi truy cập từ danh sách theo REF 2.

h3. Actual
Thanh Breadcrumb hiển thị sai cấu trúc phân cấp so với yêu cầu nghiệp vụ.

h3. Evidence
{code}
UI Render: Incorrect breadcrumb sequence from list view
{code}
Attachments: screenshots/execution/screenshot_TC_UC08_036.png

h3. Root Cause (đã verify)
Cấu hình ánh xạ đường dẫn Breadcrumb trên giao diện chưa phân tách đúng luồng điều hướng nguồn xuất phát từ danh sách.
Verify: Kiểm tra lịch sử route và so sánh hiển thị breadcrumb (20/20 lần).

h3. Trace
* Test Case: TC_UC08_036
* Requirement: REF 2

---

### Jira Ticket: BUG-ACTUAL-006

*Summary:* [Edit Candidate] Không xóa được tệp CV hiện tại khi submit thông tin cập nhật
*Issue Type:* Bug
*Component:* Edit Candidate / CV Attachment
*Affects Version:* staging-v1.2.0
*Environment:* Staging | v1.2.0-build45 | Windows 11 | Chrome 118.0.5993.89
*Severity:* Major (đề xuất - chờ người chốt)
*Priority:* P1 (đề xuất - chờ người chốt)
*Labels:* file-upload, data-integrity
*Assigned:* N/A - team lead phân công

--- DESCRIPTION ---

h3. Mô tả
Thao tác gỡ bỏ tệp CV hiện tại trên giao diện chỉnh sửa không được lưu vào cơ sở dữ liệu sau khi bấm Submit, khiến file cũ vẫn tiếp tục tồn tại.

h3. Steps to Reproduce
# Mở màn hình Edit Candidate của bản ghi có sẵn tệp CV đính kèm
# Nhấp nút gỡ bỏ tệp CV hiện có trên giao diện form
# Nhấp nút "Submit" để lưu thông tin cập nhật
# Kiểm tra lại dữ liệu bản ghi trên màn hình chi tiết

*Repro Rate:* 20/20

h3. Expected
Tệp CV cũ phải được xóa khỏi hệ thống và cơ sở dữ liệu cập nhật trạng thái trống cho tệp đính kèm theo REF 12.

h3. Actual
Tệp CV cũ vẫn tồn tại trong cơ sở dữ liệu và tiếp tục hiển thị ở màn hình chi tiết ứng viên sau khi submit.

h3. Evidence
{code}
DB state: Attachment record remains unchanged after submit request
{code}
Attachments: screenshots/execution/screenshot_TC_UC08_029.png

h3. Root Cause (đã verify)
API endpoint tiếp nhận request cập nhật không xử lý cờ hiệu xóa file hoặc tham số rỗng từ client gửi lên.
Verify: Kiểm tra Network payload khi gửi request submit form sau khi xóa file, xác định thiếu tham số chỉ thị xóa (20/20 lần).

h3. Trace
* Test Case: TC_UC08_029
* Requirement: REF 12 / CV Attachment Management

---

### Jira Ticket: BUG-ACTUAL-007

*Summary:* [Edit Candidate] Lỗi 500 khi tải lên tệp CV vượt quá giới hạn dung lượng 5MB
*Issue Type:* Bug
*Component:* Edit Candidate / File Upload Validation
*Affects Version:* staging-v1.2.0
*Environment:* Staging | v1.2.0-build45 | Windows 11 | Chrome 118.0.5993.89
*Severity:* Major (đề xuất - chờ người chốt)
*Priority:* P2 (đề xuất - chờ người chốt)
*Labels:* file-upload, exception-handling
*Assigned:* N/A - team lead phân công

--- DESCRIPTION ---

h3. Mô tả
Hệ thống phản hồi lỗi 500 thay vì hiển thị thông báo lỗi hợp lệ khi người dùng tải lên tệp CV có dung lượng vượt quá giới hạn 5MB.

h3. Steps to Reproduce
# Mở màn hình Edit Candidate
# Chọn tệp CV có dung lượng lớn hơn 5MB để đính kèm
# Nhấn nút "Submit" và quan sát phản hồi từ hệ thống

*Repro Rate:* 20/20

h3. Expected
Hệ thống phải kiểm tra dung lượng tệp, từ chối xử lý và hiển thị thông báo lỗi cảnh báo hợp lệ mà không làm gián đoạn hệ thống.

h3. Actual
Hệ thống không chặn file lớn, gây ra ngoại lệ chưa được xử lý ở server và trả về trang lỗi 500 Internal Server Error.

h3. Evidence
{code}
HTTP/1.1 500 Internal Server Error
{code}
Attachments: screenshots/execution/screenshot_TC_UC08_031.png

h3. Root Cause (đã verify)
Thiếu cơ chế validation dung lượng tệp tin ở client-side lẫn server-side, dẫn đến unhandled exception khi xử lý payload lớn.
Verify: Upload file > 5MB liên tục đều trả về mã lỗi 500 (20/20 lần).

h3. Trace
* Test Case: TC_UC08_031
* Requirement: REF 12 / File size restriction (Max 5MB)

---

### Jira Ticket: BUG-ACTUAL-008

*Summary:* [Navigation] Các phần tử Breadcrumb không thể click để điều hướng
*Issue Type:* Bug
*Component:* Breadcrumb Navigation
*Affects Version:* staging-v1.2.0
*Environment:* Staging | v1.2.0-build45 | Windows 11 | Chrome 118.0.5993.89
*Severity:* Minor (đề xuất - chờ người chốt)
*Priority:* P2 (đề xuất - chờ người chốt)
*Labels:* ui, navigation
*Assigned:* N/A - team lead phân công

--- DESCRIPTION ---

h3. Mô tả
Các mục phân cấp trên thanh điều hướng Breadcrumb hiển thị dưới dạng văn bản thuần túy và không hỗ trợ tính năng click để chuyển hướng nhanh.

h3. Steps to Reproduce
# Mở màn hình Edit Candidate
# Di chuyển chuột đến các mục phân cấp trên thanh Breadcrumb (ví dụ mục "Candidate")
# Thao tác nhấp chuột trái vào các liên kết danh mục này

*Repro Rate:* 20/20

h3. Expected
Các phần tử trên thanh Breadcrumb phải chứa liên kết cho phép người dùng click để chuyển hướng nhanh về màn hình tương ứng theo REF 2.

h3. Actual
Các phần tử chỉ hiển thị dưới dạng văn bản tĩnh (plain text), không chứa thẻ liên kết hay sự kiện click.

h3. Evidence
{code}
DOM Element: Breadcrumb items rendered as plain text without <a> tags
{code}
Attachments: screenshots/execution/screenshot_TC_UC08_035.png

h3. Root Cause (đã verify)
Thành phần Breadcrumb component được thiết lập render thuần túy dạng văn bản tĩnh mà thiếu thẻ điều hướng gắn kèm URL.
Verify: Kiểm tra DOM qua DevTools xác định các mục breadcrumb không chứa thẻ liên kết tương tác (20/20 lần).

h3. Trace
* Test Case: TC_UC08_035
* Requirement: REF 2

---

### Jira Ticket: BUG-ACTUAL-009

*Summary:* [Edit Candidate] Nút Cancel điều hướng sai về danh sách thay vì trang chi tiết
*Issue Type:* Bug
*Component:* Edit Candidate / Navigation Flow
*Affects Version:* staging-v1.2.0
*Environment:* Staging | v1.2.0-build45 | Windows 11 | Chrome 118.0.5993.89
*Severity:* Medium (đề xuất - chờ người chốt)
*Priority:* P2 (đề xuất - chờ người chốt)
*Labels:* navigation, workflow
*Assigned:* N/A - team lead phân công

--- DESCRIPTION ---

h3. Mô tả
Khi người dùng truy cập trang chỉnh sửa từ màn hình chi tiết và bấm nút "Cancel", hệ thống điều hướng nhầm về trang danh sách thay vì quay lại trang chi tiết.

h3. Steps to Reproduce
# Truy cập vào trang Candidate Details, sau đó bấm nút "Edit" để vào màn hình Edit Candidate
# Thao tác nhấn vào nút "Cancel" trên form chỉnh sửa
# Quan sát trang được chuyển hướng đến

*Repro Rate:* 20/20

h3. Expected
Hệ thống phải chuyển hướng người dùng quay về trang "Candidate Details" theo thiết kế nghiệp vụ REF 22.

h3. Actual
Hệ thống chuyển hướng người dùng về trang "Candidate List".

h3. Evidence
{code}
Route Redirect: Expected /candidates/detail -> Actual /candidates/list
{code}
Attachments: screenshots/execution/screenshot_TC_UC08_033.png

h3. Root Cause (đã verify)
Hành động của nút Cancel được gắn cố định một đường dẫn chuyển hướng cứng về trang danh sách thay vì xử lý điều hướng động theo nguồn xuất phát (referrer).
Verify: Kiểm tra event handler của nút Cancel trỏ cứng về route list (20/20 lần).

h3. Trace
* Test Case: TC_UC08_033
* Requirement: REF 22

---

### Jira Ticket: BUG-ACTUAL-010

*Summary:* [API] Backend chấp nhận cập nhật giá trị Status ứng viên qua PUT request
*Issue Type:* Bug
*Component:* API Backend / Candidate Status Validation
*Affects Version:* staging-v1.2.0
*Environment:* Staging | v1.2.0-build45 | Postman / API Client
*Severity:* Major (đề xuất - chờ người chốt)
*Priority:* P1 (đề xuất - chờ người chốt)
*Labels:* api, security, backend
*Assigned:* N/A - team lead phân công

--- DESCRIPTION ---

h3. Mô tả
API backend không kiểm tra quyền hạn và chấp nhận cập nhật trực tiếp giá trị trường Status từ request gửi lên, vi phạm quy định dữ liệu trạng thái.

h3. Steps to Reproduce
# Gửi một HTTP PUT request cập nhật thông tin ứng viên qua API client
# Đính kèm trường "status" với một giá trị tùy ý trong payload request
# Gửi request và kiểm tra phản hồi từ server cũng như dữ liệu trong DB

*Repro Rate:* 20/20

h3. Expected
Backend phải từ chối hoặc bỏ qua mọi thay đổi đối với trường "status" được gửi từ client, đảm bảo tính toàn vẹn dữ liệu theo BRL-8-02.

h3. Actual
API chấp nhận cập nhật trực tiếp giá trị Status được gửi lên từ request vào cơ sở dữ liệu.

h3. Evidence
{code}
Request: PUT /api/v1/candidates/164
Payload: {"status": "Accepted"}
Response: HTTP 200 OK (Status successfully updated in DB)
{code}
Attachments: screenshots/execution/screenshot_TC_UC08_011.png

h3. Root Cause (đã verify)
Backend thiếu cơ chế kiểm tra bảo mật và loại bỏ trường dữ liệu nhạy cảm (Status) khỏi danh sách các trường cho phép cập nhật trong hàm xử lý request PUT.
Verify: Gửi payload chứa trường status qua API và nhận phản hồi thành công cập nhật dữ liệu (20/20 lần).

h3. Trace
* Test Case: TC_UC08_011
* Requirement: BRL-8-02