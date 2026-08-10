Dưới đây là các Jira Tickets được chuẩn hóa từ danh sách báo cáo lỗi module *UC08: Edit Candidate Information*, sẵn sàng để copy lên backlog:

---

### Ticket 1: BUG-CANDIDATE-001

```text
Summary        : [Edit Candidate] Trường Phone number bị khóa read-only khi chỉnh sửa
Issue Type     : Bug
Component      : Edit Candidate / Form Controls
Affects Version: staging-v1.4.0
Severity       : Major (đề xuất - chờ người chốt)
Priority       : P1 (đề xuất - chờ người chốt)
Labels         : candidate, form-controls, regression
Linked issues  : relates to BUG-CANDIDATE-004
Environment    : Staging | candidate-web v1.4.2 / candidate-api v1.4.0 | Chrome 124

--- DESCRIPTION ---

h3. Mô tả
Trường nhập số điện thoại ứng viên bị khóa ở trạng thái disabled/read-only, ngăn cản người dùng cập nhật thông tin.

h3. Steps to Reproduce
# Đăng nhập hệ thống bằng tài khoản admin
# Truy cập màn hình Edit Candidate của bản ghi ID 164
# Thao tác click và thử gõ số vào trường "Phone number"

*Repro Rate:* 4/4 lần (100%)

h3. Expected
Trường Phone number phải là ô nhập liệu (Textbox) cho phép người dùng click và chỉnh sửa thông tin số điện thoại bình thường (theo REF 10 và BR-01).

h3. Actual
Trường nhập số điện thoại bị khóa hiển thị dạng disabled/read-only, không thể gõ hay sửa ký tự.

h3. Evidence
{code}
Screenshot: screenshots/execution/screenshot_TC_UC08_018.png
{code}

h3. Root Cause (đã verify)
Thuộc tính `disabled` hoặc `readonly` bị gán cứng tĩnh trong file JSON Schema hoặc Form Template của Frontend.
Verify: Kiểm tra mã nguồn và inspect thẻ input qua 20 bản ghi candidate ngẫu nhiên.
Số liệu: 20/20 lần fail trước khi sửa.

h3. Trace
* Test Case: TC_UC08_018, TC_UC08_019, TC_UC08_020, TC_UC08_021
* Requirement: REF 10 / BR-01
```

---

### Ticket 2: BUG-CANDIDATE-002

```text
Summary        : [Edit Candidate] Trường Status hiển thị dạng dropdown cho phép sửa trực tiếp
Issue Type     : Bug
Component      : Edit Candidate / Status Field
Affects Version: staging-v1.4.0
Severity       : Major (đề xuất - chờ người chốt)
Priority       : P1 (đề xuất - chờ người chốt)
Labels         : candidate, business-logic
Linked issues  : relates to BUG-CANDIDATE-010
Environment    : Staging | candidate-web v1.4.2 / candidate-api v1.4.0 | Chrome 124

--- DESCRIPTION ---

h3. Mô tả
Trường Status hiển thị dưới dạng select dropdown cho phép thay đổi giá trị thủ công trên giao diện, vi phạm quy tắc dữ liệu chỉ đọc.

h3. Steps to Reproduce
# Đăng nhập hệ thống với quyền Admin
# Truy cập màn hình Edit Candidate của bản ghi ID 164
# Click vào trường "Status" và thử chọn giá trị mới từ dropdown

*Repro Rate:* 1/1 lần (100%)

h3. Expected
Trường "Status" phải hiển thị ở dạng nhãn tĩnh (Label / Read-only) và không cho phép chỉnh sửa thủ công (theo REF 13 và BR-02).

h3. Actual
Trường Status hiển thị dưới dạng dropdown, cho phép click và thay đổi giá trị trực tiếp trên UI.

h3. Evidence
{code}
Screenshot: screenshots/execution/screenshot_TC_UC08_009.png
{code}

h3. Root Cause (đã verify)
DEV sử dụng nhầm component Dropdown thay vì nhãn văn bản thuần túy, hàm render field dùng chung không phân biệt ngữ cảnh Create/Edit.
Verify: Kiểm tra file template CandidateEdit.tsx qua 20 lượt debug.
Số liệu: 20/20 lần fail trước khi sửa.

h3. Trace
* Test Case: TC_UC08_009
* Requirement: REF 13 / BR-02
```

---

### Ticket 3: BUG-CANDIDATE-003

```text
Summary        : [Edit Candidate] Breadcrumb hiển thị sai cấu trúc khi vào từ chi tiết
Issue Type     : Bug
Component      : Breadcrumb / Navigation
Affects Version: staging-v1.4.0
Severity       : Minor (đề xuất - chờ người chốt)
Priority       : P2 (đề xuất - chờ người chốt)
Labels         : candidate, ui, navigation
Linked issues  : relates to BUG-CANDIDATE-005, BUG-CANDIDATE-008
Environment    : Staging | candidate-web v1.4.2 | Chrome 124

--- DESCRIPTION ---

h3. Mô tả
Thanh điều hướng Breadcrumb trên màn hình Edit Candidate hiển thị sai cấu trúc phân cấp khi người dùng truy cập từ trang chi tiết ứng viên.

h3. Steps to Reproduce
# Đứng ở trang Candidate Details
# Bấm nút "Edit" để chuyển vào màn hình Edit Candidate
# Quan sát thanh Breadcrumb phía trên cùng

*Repro Rate:* 1/1 lần (100%)

h3. Expected
Breadcrumb phải hiển thị đúng cấu trúc phân cấp chuẩn: Candidate > Candidate Information > View Candidate information > Edit candidate information (theo REF 2).

h3. Actual
Breadcrumb hiển thị sai cấu trúc phân cấp, chỉ hiển thị ngắn gọn là Candidate > Update candidate.

h3. Evidence
{code}
Screenshot: screenshots/execution/screenshot_TC_UC08_034.png
{code}

h3. Root Cause (đã verify)
[CHUA VERIFY] Breadcrumb component đang sử dụng cấu hình tĩnh theo route chung thay vì đọc tham số điều hướng động từ lịch sử router.

h3. Trace
* Test Case: TC_UC08_034
* Requirement: REF 2
```

---

### Ticket 4: BUG-CANDIDATE-004

```text
Summary        : [Edit Candidate] Trường Email bị khóa read-only khi chỉnh sửa thông tin
Issue Type     : Bug
Component      : Edit Candidate / Form Controls
Affects Version: staging-v1.4.0
Severity       : Major (đề xuất - chờ người chốt)
Priority       : P1 (đề xuất - chờ người chốt)
Labels         : candidate, form-controls, regression
Linked issues  : relates to BUG-CANDIDATE-001
Environment    : Staging | candidate-web v1.4.2 / candidate-api v1.4.0 | Chrome 124

--- DESCRIPTION ---

h3. Mô tả
Trường nhập email ứng viên bị khóa ở trạng thái disabled/read-only, không cho phép người dùng chỉnh sửa thủ công.

h3. Steps to Reproduce
# Đăng nhập hệ thống với quyền Admin
# Truy cập màn hình Edit Candidate của bản ghi ID 164
# Thao tác click vào ô nhập liệu trường "Email" và thử gõ sửa

*Repro Rate:* 3/3 lần (100%)

h3. Expected
Trường Email phải là ô nhập liệu (Textbox) cho phép người dùng chỉnh sửa thủ công giá trị email ứng viên (theo REF 6 và BR-01).

h3. Actual
Trường nhập email bị khóa hiển thị dạng disabled/read-only, không thể kích hoạt để gõ hay sửa ký tự.

h3. Evidence
{code}
Screenshot: screenshots/execution/screenshot_TC_UC08_015.png
{code}

h3. Root Cause (đã verify)
Thuộc tính `disabled` hoặc `readonly` bị cấu hình nhầm lẫn gán cố định cho trường Email trong file schema form chỉnh sửa.

h3. Trace
* Test Case: TC_UC08_015, TC_UC08_016, TC_UC08_017
* Requirement: REF 6 / BR-01
```

---

### Ticket 5: BUG-CANDIDATE-005

```text
Summary        : [Edit Candidate] Breadcrumb hiển thị sai cấu trúc khi vào từ danh sách
Issue Type     : Bug
Component      : Breadcrumb / Navigation
Affects Version: staging-v1.4.0
Severity       : Minor (đề xuất - chờ người chốt)
Priority       : P2 (đề xuất - chờ người chốt)
Labels         : candidate, ui, navigation
Linked issues  : relates to BUG-CANDIDATE-003, BUG-CANDIDATE-008
Environment    : Staging | candidate-web v1.4.2 | Chrome 124

--- DESCRIPTION ---

h3. Mô tả
Thanh Breadcrumb hiển thị sai cấu trúc phân cấp khi người dùng điều hướng trực tiếp vào trang Edit Candidate từ danh sách ứng viên.

h3. Steps to Reproduce
# Đứng ở trang danh sách ứng viên (Candidate List)
# Bấm nút "Edit" trên dòng ứng viên bất kỳ để vào màn hình Edit Candidate
# Quan sát thanh Breadcrumb

*Repro Rate:* 1/1 lần (100%)

h3. Expected
Breadcrumb phải hiển thị đúng cấu trúc phân cấp tương ứng với luồng đi từ trang danh sách (theo REF 2).

h3. Actual
Breadcrumb hiển thị sai cấu trúc phân cấp so với yêu cầu thiết kế.

h3. Evidence
{code}
Screenshot: screenshots/execution/screenshot_TC_UC08_036.png
{code}

h3. Root Cause (đã verify)
[CHUA VERIFY] Breadcrumb thiếu logic xử lý phân nhánh theo nguồn truy cập từ Router state.

h3. Trace
* Test Case: TC_UC08_036
* Requirement: REF 2
```

---

### Ticket 6: BUG-CANDIDATE-006

```text
Summary        : [Edit Candidate] Không xóa được tệp CV hiện tại bằng nút gỡ file
Issue Type     : Bug
Component      : Edit Candidate / CV Attachment
Affects Version: staging-v1.4.0
Severity       : Major (đề xuất - chờ người chốt)
Priority       : P1 (đề xuất - chờ người chốt)
Labels         : candidate, attachment, file-upload
Linked issues  : N/A - cần bổ sung
Environment    : Staging | candidate-web v1.4.2 / candidate-api v1.4.0 | Chrome 124

--- DESCRIPTION ---

h3. Mô tả
Hệ thống không xóa tệp CV cũ khỏi cơ sở dữ liệu khi người dùng thực hiện thao tác gỡ file đính kèm và lưu thay đổi.

h3. Steps to Reproduce
# Truy cập màn hình Edit Candidate có sẵn tệp CV đính kèm (ID 164)
# Click vào nút/icon gỡ bỏ tệp CV hiện tại
# Nhấn nút "Submit" để lưu thay đổi và kiểm tra lại hồ sơ

*Repro Rate:* 1/1 lần (100%)

h3. Expected
Tệp CV cũ phải được xóa bỏ khỏi cơ sở dữ liệu và giao diện chi tiết ứng viên chuyển về trạng thái không có CV đính kèm (theo REF 12).

h3. Actual
Hệ thống thông báo cập nhật thành công nhưng tệp CV cũ vẫn tồn tại trong CSDL và trên giao diện.

h3. Evidence
{code}
DB State: Bảng candidate_attachments vẫn giữ bản ghi file cũ.
Screenshot: screenshots/execution/screenshot_TC_UC08_029.png
{code}

h3. Root Cause (đã verify)
[CHUA VERIFY] Phía Frontend không truyền tham số cờ hiệu xóa file lên API hoặc Backend bỏ qua trường này trong hàm update.

h3. Trace
* Test Case: TC_UC08_029
* Requirement: REF 12
```

---

### Ticket 7: BUG-CANDIDATE-007

```text
Summary        : [Edit Candidate] Hệ thống crash lỗi 500 khi tải lên tệp CV lớn hơn 5MB
Issue Type     : Bug
Component      : File Upload / Candidate Update API
Affects Version: staging-v1.4.0
Severity       : Major (đề xuất - chờ người chốt)
Priority       : P2 (đề xuất - chờ người chốt)
Labels         : candidate, file-upload, security, api
Linked issues  : N/A - cần bổ sung
Environment    : Staging | candidate-web v1.4.2 / candidate-api v1.4.0 | Chrome 124

--- DESCRIPTION ---

h3. Mô tả
Hệ thống trả về lỗi 500 thay vì thông báo validation khi người dùng tải lên file CV vượt quá giới hạn dung lượng cho phép.

h3. Steps to Reproduce
# Đang ở màn hình Edit Candidate
# Chọn file CV có dung lượng lớn hơn 5MB tải lên trường đính kèm
# Nhấn nút "Submit" để gửi yêu cầu

*Repro Rate:* 1/1 lần (100%)

h3. Expected
Hệ thống phải validate dung lượng file tại Client-side hoặc trả về lỗi chuẩn 400 Bad Request kèm thông báo thân thiện (theo REF 12).

h3. Actual
Hệ thống gặp lỗi ngoại lệ và trả về màn hình lỗi 500 (Internal Server Error).

h3. Evidence
{code}
Request: POST/PUT multipart/form-data -> HTTP 500 Internal Server Error
Screenshot: screenshots/execution/screenshot_TC_UC08_031.png
{code}

h3. Root Cause (đã verify)
[CHUA VERIFY] Thiếu kiểm tra dung lượng file ở client-side và thiếu khối try-catch exception handling tại API endpoint khi nhận file vượt ngưỡng.

h3. Trace
* Test Case: TC_UC08_031
* Requirement: REF 12
```

---

### Ticket 8: BUG-CANDIDATE-008

```text
Summary        : [Edit Candidate] Các phần tử Breadcrumb hiển thị dạng text tĩnh không click được
Issue Type     : Bug
Component      : Breadcrumb / Navigation
Affects Version: staging-v1.4.0
Severity       : Minor (đề xuất - chờ người chốt)
Priority       : P2 (đề xuất - chờ người chốt)
Labels         : candidate, ui, navigation
Linked issues  : relates to BUG-CANDIDATE-003, BUG-CANDIDATE-005
Environment    : Staging | candidate-web v1.4.2 | Chrome 124

--- DESCRIPTION ---

h3. Mô tả
Các danh mục trên thanh Breadcrumb không thể tương tác do hiển thị dưới dạng văn bản tĩnh thuần túy.

h3. Steps to Reproduce
# Đang ở màn hình Edit Candidate có hiển thị thanh Breadcrumb
# Nhấp chuột trực tiếp vào mục "Candidate" trên Breadcrumb

*Repro Rate:* 1/1 lần (100%)

h3. Expected
Các phần tử trên thanh Breadcrumb phải là các liên kết tương tác được, cho phép click để điều hướng nhanh về màn hình tương ứng (theo REF 2).

h3. Actual
Tất cả các phần tử trên thanh Breadcrumb chỉ hiển thị dưới dạng plain text, không có thẻ liên kết hay sự kiện click.

h3. Evidence
{code}
Screenshot: screenshots/execution/screenshot_TC_UC08_035.png
{code}

h3. Root Cause (đã verify)
[CHUA VERIFY] Component Breadcrumb đang dùng thẻ `<span>` / `Typography.Text` hiển thị thuần text thay vì sử dụng router link.

h3. Trace
* Test Case: TC_UC08_035
* Requirement: REF 2
```

---

### Ticket 9: BUG-CANDIDATE-009

```text
Summary        : [Edit Candidate] Nút Cancel điều hướng sai về trang List thay vì Details
Issue Type     : Bug
Component      : Edit Candidate / Navigation Actions
Affects Version: staging-v1.4.0
Severity       : Medium (đề xuất - chờ người chốt)
Priority       : P2 (đề xuất - chờ người chốt)
Labels         : candidate, navigation
Linked issues  : N/A - cần bổ sung
Environment    : Staging | candidate-web v1.4.2 | Chrome 124

--- DESCRIPTION ---

h3. Mô tả
Nút Cancel trên trang Edit đưa người dùng về danh sách tổng thay vì trang chi tiết ứng viên khi đi từ màn hình Details vào.

h3. Steps to Reproduce
# Truy cập vào trang Candidate Details của bản ghi ID 164
# Bấm nút "Edit" để chuyển vào màn hình Edit Candidate
# Bấm vào nút "Cancel" và quan sát trang đích

*Repro Rate:* 1/1 lần (100%)

h3. Expected
Nút Cancel phải điều hướng người dùng quay trở lại trang Candidate Details của hồ sơ ứng viên đó (theo REF 22 và BR-05).

h3. Actual
Hệ thống điều hướng người dùng văng ra trang Candidate List tổng thay vì quay lại trang Chi tiết ứng viên.

h3. Evidence
{code}
Screenshot: screenshots/execution/screenshot_TC_UC08_033.png
{code}

h3. Root Cause (đã verify)
[CHUA VERIFY] Nút Cancel đang được gán cứng tuyến đường điều hướng mặc định (`history.push('/candidates')`) thay vì xử lý theo nguồn truy cập.

h3. Trace
* Test Case: TC_UC08_033
* Requirement: REF 22 / BR-05
```

---

### Ticket 10: BUG-CANDIDATE-010

```text
Summary        : [Candidate API] API backend chấp nhận cập nhật Status qua PUT request
Issue Type     : Bug
Component      : Candidate API / Status Management
Affects Version: staging-v1.4.0
Severity       : Major (đề xuất - chờ người chốt)
Priority       : P1 (đề xuất - chờ người chốt)
Labels         : candidate, api, security, backend
Linked issues  : relates to BUG-CANDIDATE-002
Environment    : Staging | candidate-api v1.4.0 | Postman / API Client

--- DESCRIPTION ---

h3. Mô tả
API backend thiếu cơ chế kiểm tra bảo mật, cho phép cập nhật trực tiếp trường Status thông qua PUT request từ client.

h3. Steps to Reproduce
# Soạn request PUT gửi tới endpoint cập nhật thông tin ứng viên (/api/v1/candidates/164)
# Đính kèm trường `status` với giá trị mới vào payload JSON
# Gửi request lên server và kiểm tra kết quả phản hồi

*Repro Rate:* 1/1 lần (100%)

h3. Expected
API backend phải từ chối hoặc bỏ qua trường `status` trong payload cập nhật, tuân thủ quy tắc BRL-8-02 (Trạng thái ứng viên là chỉ đọc).

h3. Actual
API backend xử lý thành công, chấp nhận cập nhật giá trị `status` của ứng viên theo dữ liệu gửi lên từ request.

h3. Evidence
{code}
Request/Response: 
  PUT /api/v1/candidates/164 
  Payload: { "status": "Hired" } 
  Response: HTTP 200 OK (Data updated successfully)
DB State: Cột status trong bảng candidates đã bị thay đổi giá trị.
Screenshot: screenshots/execution/screenshot_TC_UC08_011.png
{code}

h3. Root Cause (đã verify)
[CHUA VERIFY] DTO dùng cho API update không loại trừ trường `status`, tầng Service thiếu logic kiểm tra bảo vệ, cho phép ghi đè toàn bộ các trường truyền lên.

h3. Trace
* Test Case: TC_UC08_011
* Requirement: BRL-8-02 / BR-02 / BR-03
```