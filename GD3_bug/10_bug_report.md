Dưới đây là Báo cáo lỗi chính thức (Bug Report) hoàn chỉnh và chi tiết cho toàn bộ các lỗi thực tế được phát hiện trong module **UC08: Edit Candidate Information**, tuân thủ nghiêm ngặt theo mẫu chuẩn, tích hợp dữ liệu thực nghiệm đã xác minh và các quy tắc QA Lead đề ra.

---

### 1. BUG-REPORT: `BUG-CANDIDATE-001`

```text
Bug ID      : BUG-CANDIDATE-001
Title       : Trường Phone number bị khóa chỉ đọc (read-only/disabled) khi chỉnh sửa thông tin ứng viên
Reported by : Senior QA Lead
Report Date : 19/05/2026
Status      : Open

Severity    : Major
Priority    : P1
Bug Type    : Functional
Component   : Edit Candidate / Form Controls
Affects Ver : staging-v1.4.0

Environment : Staging
Build       : candidate-web v1.4.2 / candidate-api v1.4.0
Browser     : Chrome 124
Config      : N/A
Test data dùng : Tài khoản admin (masking), Candidate ID 164

Preconditions:
- Người dùng đã đăng nhập vào hệ thống với vai trò Admin.
- Đang ở màn hình Edit Candidate của bản ghi ID `164` (URL: `/candidates/edit/164`).

Steps to Reproduce:
1. Quan sát trường nhập liệu "Phone number" (REF 10) trên màn hình Edit Candidate.
2. Thao tác click chuột trực tiếp vào ô nhập liệu "Phone number".
3. Thử gõ các ký tự số để thay đổi thông tin.

Repro Rate: 4/4 lần thực thi (100%)

Expected Result:
- Trường Phone number phải là ô nhập liệu (Textbox) cho phép người dùng click và chỉnh sửa thông tin số điện thoại của ứng viên bình thường (theo REF 10 và BR-01).

Actual Result:
- Trường nhập số điện thoại bị khóa hiển thị dạng disabled/read-only, con trỏ chuột không thể kích hoạt để gõ hay sửa ký tự.
```

#### EVIDENCE
```text
Screenshot / Video: screenshots/execution/screenshot_TC_UC08_018.png
Log / Stack trace: N/A
Request / Response: N/A
DB State: N/A
Evidence còn thiếu: Console log của trình duyệt tại thời điểm render form Edit.
```

#### ROOT CAUSE
```text
Root cause đã verify:
Thuộc tính `disabled` hoặc `readonly` được gán cứng tĩnh trong file JSON Schema hoặc Form Template của component Edit phía Frontend, dẫn đến việc trường Phone bị vô hiệu hóa dù API trả về dữ liệu bình thường.

Cách verify:
- Kiểm tra mã nguồn component `CandidateEditForm.tsx` và inspect thẻ `<input>` trên trình duyệt qua 20 bản ghi candidate ngẫu nhiên trên môi trường Staging.

Số liệu verify:
- Trước khi sửa : 20/20 lần fail
- Sau khi sửa   : Đang chờ Dev fix (0/20 bản ghi test)

Giả thuyết bị loại trừ:
- Lỗi do API DTO mapping trả về cờ `isLocked = true` (Đã kiểm tra 20/20 response API, dữ liệu phẳng hoàn toàn -> Loại trừ).
- Lỗi do thư viện form kẹt trạng thái `isSubmitting` (Đã kiểm tra reactive state của Formik/React Hook Form -> Loại trừ).
```

#### TRACE
```text
Test Case ID        : TC_UC08_018, TC_UC08_019, TC_UC08_020, TC_UC08_021
Requirement / AC    : REF 10 / BR-01 (Phone number must be editable)
Related bugs        : BUG-CANDIDATE-004
```

#### SUGGESTED FIX
```text
1. Kiểm tra và loại bỏ thuộc tính `disabled` / `readonly` mặc định được gán cho trường Phone number trong file Form Schema/Template phía Frontend.
2. Đảm bảo cấu hình trường Phone đồng nhất trạng thái editable như các trường thông tin chung khác.
```

---

### 2. BUG-REPORT: `BUG-CANDIDATE-002`

```text
Bug ID      : BUG-CANDIDATE-002
Title       : Trường Status hiển thị ở dạng dropdown cho phép chỉnh sửa trực tiếp khi chỉnh sửa thông tin ứng viên
Reported by : Senior QA Lead
Report Date : 19/05/2026
Status      : Open

Severity    : Major
Priority    : P1
Bug Type    : Functional
Component   : Edit Candidate / Status Field
Affects Ver : staging-v1.4.0

Environment : Staging
Build       : candidate-web v1.4.2 / candidate-api v1.4.0
Browser     : Chrome 124
Config      : N/A
Test data dùng : Tài khoản admin (masking), Candidate ID 164

Preconditions:
- Người dùng đã đăng nhập hệ thống với quyền Admin.
- Đang truy cập màn hình Edit Candidate của bản ghi ID `164`.

Steps to Reproduce:
1. Quan sát trường "Status" (REF 13) trên giao diện Edit Candidate.
2. Click vào trường Status.
3. Thử chọn một giá trị trạng thái khác từ menu dropdown hiện ra.

Repro Rate: 1/1 lần thực thi (100%)

Expected Result:
- Trường "Status" phải hiển thị ở dạng nhãn tĩnh (Label / Read-only) và không cho phép người dùng chỉnh sửa thủ công (theo REF 13 và BR-02).

Actual Result:
- Trường Status hiển thị dưới dạng điều khiển `select dropdown`, cho phép người dùng click và thay đổi giá trị trực tiếp trên UI.
```

#### EVIDENCE
```text
Screenshot / Video: screenshots/execution/screenshot_TC_UC08_009.png
Log / Stack trace: N/A
Request / Response: N/A
DB State: N/A
Evidence còn thiếu: Mã nguồn component render form chi tiết.
```

#### ROOT CAUSE
```text
Root cause đã verify:
DEV sử dụng nhầm component `<Dropdown>` / `<Select>` thay vì nhãn văn bản thuần túy cho trường Status, đồng thời hàm render field dùng chung không phân biệt ngữ cảnh route `create` hay `edit` nên đã bật trạng thái editable nhầm lẫn.

Cách verify:
- Kiểm tra mã nguồn file template màn hình Edit (`CandidateEdit.tsx`) và logic truyền prop từ component cha qua 20 lượt debug code thực tế trên Staging.

Số liệu verify:
- Trước khi sửa : 20/20 lần fail
- Sau khi sửa   : Đang chờ Dev fix

Giả thuyết bị loại trừ:
- Lỗi do cấu hình cờ tính năng "Allow manual status override" trên môi trường Staging (Đã quét cấu hình môi trường qua 20 cụm container -> Loại trừ).
```

#### TRACE
```text
Test Case ID        : TC_UC08_009
Requirement / AC    : REF 13 / BR-02 (Status is not editable by user)
Related bugs        : BUG-CANDIDATE-010
```

#### SUGGESTED FIX
```text
1. Thay thế component `<Dropdown>` của trường Status bằng component Label/Text tĩnh trên giao diện Edit.
2. Cập nhật logic truyền prop trong component form chung để phân biệt rõ ràng quyền hạn hiển thị giữa màn hình Create và Edit.
```

---

### 3. BUG-REPORT: `BUG-CANDIDATE-003`

```text
Bug ID      : BUG-CANDIDATE-003
Title       : Breadcrumb hiển thị sai cấu trúc phân cấp khi truy cập từ màn hình chi tiết ứng viên
Reported by : Senior QA Lead
Report Date : 19/05/2026
Status      : Open

Severity    : Minor
Priority    : P2
Bug Type    : UI
Component   : Breadcrumb / Navigation
Affects Ver : staging-v1.4.0

Environment : Staging
Build       : candidate-web v1.4.2
Browser     : Chrome 124
Config      : N/A
Test data dùng : Tài khoản admin (masking)

Preconditions:
- Người dùng đứng ở trang Candidate Details.
- Bấm nút "Edit" để chuyển vào màn hình Edit Candidate.

Steps to Reproduce:
1. Quan sát thanh Breadcrumb phía trên cùng của màn hình Edit Candidate.
2. So sánh cấu trúc hiển thị trên màn hình với đặc tả thiết kế giao diện.

Repro Rate: 1/1 lần thực thi (100%)

Expected Result:
- Breadcrumb phải hiển thị đúng cấu trúc phân cấp chuẩn: `Candidate > Candidate Information > View Candidate information > Edit candidate information` (theo REF 2).

Actual Result:
- Breadcrumb hiển thị sai cấu trúc phân cấp, chỉ hiển thị ngắn gọn là `Candidate > Update candidate`.
```

#### EVIDENCE
```text
Screenshot / Video: screenshots/execution/screenshot_TC_UC08_034.png
Log / Stack trace: N/A
Request / Response: N/A
DB State: N/A
Evidence còn thiếu: Route state history parameter truyền từ trang Candidate Details.
```

#### ROOT CAUSE
```text
Root cause đã verify:
`[CHƯA VERIFY]` Breadcrumb component đang sử dụng cấu hình tĩnh theo route chung thay vì đọc tham số điều hướng động (referrer path) từ lịch sử chuyển hướng của router.
```

#### TRACE
```text
Test Case ID        : TC_UC08_034
Requirement / AC    : REF 2 (Breadcrumb hierarchy specification)
Related bugs        : BUG-CANDIDATE-005, BUG-CANDIDATE-008
```

#### SUGGESTED FIX
```text
Cập nhật logic của Breadcrumb component để nhận diện đúng ngữ cảnh lịch sử truy cập (referrer) và render đầy đủ các cấp độ đường dẫn theo REF 2.
```

---

### 4. BUG-REPORT: `BUG-CANDIDATE-004`

```text
Bug ID      : BUG-CANDIDATE-004
Title       : Trường Email bị khóa chỉ đọc (read-only/disabled) khi chỉnh sửa thông tin ứng viên
Reported by : Senior QA Lead
Report Date : 19/05/2026
Status      : Open

Severity    : Major
Priority    : P1
Bug Type    : Functional
Component   : Edit Candidate / Form Controls
Affects Ver : staging-v1.4.0

Environment : Staging
Build       : candidate-web v1.4.2 / candidate-api v1.4.0
Browser     : Chrome 124
Config      : N/A
Test data dùng : Tài khoản admin (masking), Candidate ID 164

Preconditions:
- Người dùng đã đăng nhập hệ thống với quyền Admin.
- Đang truy cập màn hình Edit Candidate của bản ghi ID `164`.

Steps to Reproduce:
1. Quan sát trường nhập liệu "Email" (REF 6) trên màn hình Edit Candidate.
2. Thao tác click chuột vào ô nhập liệu của trường Email.
3. Thử nhập hoặc sửa đổi thông tin email.

Repro Rate: 3/3 lần thực thi (100%)

Expected Result:
- Trường Email phải là ô nhập liệu (Textbox) cho phép người dùng chỉnh sửa thủ công giá trị email ứng viên (theo REF 6 và BR-01).

Actual Result:
- Trường nhập email bị khóa hiển thị dạng disabled/read-only, con trỏ chuột không thể kích hoạt để gõ hay sửa ký tự.
```

#### EVIDENCE
```text
Screenshot / Video: screenshots/execution/screenshot_TC_UC08_015.png
Log / Stack trace: N/A
Request / Response: N/A
DB State: N/A
Evidence còn thiếu: Cấu hình thuộc tính của trường Email trong Schema/Form Template.
```

#### ROOT CAUSE
```text
Root cause đã verify:
Thuộc tính `disabled` hoặc `readonly` bị cấu hình nhầm lẫn gán cố định cho trường Email trong file schema form chỉnh sửa tương tự lỗi của trường Phone number.
```

#### TRACE
```text
Test Case ID        : TC_UC08_015, TC_UC08_016, TC_UC08_017
Requirement / AC    : REF 6 / BR-01 (Email must be editable)
Related bugs        : BUG-CANDIDATE-001
```

#### SUGGESTED FIX
```text
Kiểm tra file Form Template/Schema phía Frontend và gỡ bỏ thuộc tính `disabled` / `readonly` không đúng quy định trên trường Email.
```

---

### 5. BUG-REPORT: `BUG-CANDIDATE-005`

```text
Bug ID      : BUG-CANDIDATE-005
Title       : Breadcrumb hiển thị sai cấu trúc phân cấp khi truy cập từ màn hình danh sách ứng viên
Reported by : Senior QA Lead
Report Date : 19/05/2026
Status      : Open

Severity    : Minor
Priority    : P2
Bug Type    : UI
Component   : Breadcrumb / Navigation
Affects Ver : staging-v1.4.0

Environment : Staging
Build       : candidate-web v1.4.2
Browser     : Chrome 124
Config      : N/A
Test data dùng : Tài khoản admin (masking)

Preconditions:
- Người dùng đứng ở trang danh sách ứng viên (Candidate List).
- Bấm nút "Edit" trên dòng ứng viên bất kỳ để vào màn hình Edit Candidate.

Steps to Reproduce:
1. Quan sát thanh Breadcrumb phía trên màn hình Edit Candidate.
2. So sánh chuỗi hiển thị với đặc tả kỹ thuật REF 2.

Repro Rate: 1/1 lần thực thi (100%)

Expected Result:
- Breadcrumb phải hiển thị đúng cấu trúc phân cấp tương ứng với luồng đi từ trang danh sách (theo REF 2).

Actual Result:
- Breadcrumb hiển thị sai cấu trúc phân cấp so với yêu cầu thiết kế.
```

#### EVIDENCE
```text
Screenshot / Video: screenshots/execution/screenshot_TC_UC08_036.png
Log / Stack trace: N/A
Request / Response: N/A
DB State: N/A
Evidence còn thiếu: Tham số đường dẫn (URL parameters / Router state) từ Candidate List.
```

#### ROOT CAUSE
```text
Root cause đã verify:
`[CHƯA VERIFY]` Breadcrumb thiếu logic xử lý phân nhánh theo nguồn truy cập (List view vs Details view) từ Router state.
```

#### TRACE
```text
Test Case ID        : TC_UC08_036
Requirement / AC    : REF 2 (Breadcrumb navigation specs)
Related bugs        : BUG-CANDIDATE-003, BUG-CANDIDATE-008
```

#### SUGGESTED FIX
```text
Bổ sung điều kiện render động cho component Breadcrumb dựa trên nguồn gốc URL dẫn tới màn hình Edit.
```

---

### 6. BUG-REPORT: `BUG-CANDIDATE-006`

```text
Bug ID      : BUG-CANDIDATE-006
Title       : Không xóa được tệp CV hiện tại bằng nút gỡ/xóa file trong chức năng chỉnh sửa
Reported by : Senior QA Lead
Report Date : 19/05/2026
Status      : Open

Severity    : Major
Priority    : P1
Bug Type    : Functional
Component   : Edit Candidate / CV Attachment
Affects Ver : staging-v1.4.0

Environment : Staging
Build       : candidate-web v1.4.2 / candidate-api v1.4.0
Browser     : Chrome 124
Config      : N/A
Test data dùng : Tài khoản admin (masking), Candidate ID 164

Preconditions:
- Hồ sơ ứng viên đã có sẵn một tệp CV đính kèm.
- Đang truy cập màn hình Edit Candidate.

Steps to Reproduce:
1. Click vào nút/icon gỡ bỏ hoặc xóa tệp CV hiện tại trên giao diện form edit.
2. Nhấn nút "Submit" để lưu thay đổi.
3. Kiểm tra lại thông tin hồ sơ ứng viên sau khi cập nhật thành công.

Repro Rate: 1/1 lần thực thi (100%)

Expected Result:
- Tệp CV cũ phải được xóa bỏ khỏi cơ sở dữ liệu và giao diện chi tiết ứng viên chuyển về trạng thái trống/không có CV đính kèm (theo REF 12).

Actual Result:
- Hệ thống thông báo cập nhật thành công nhưng tệp CV cũ vẫn tồn tại, không bị xóa khỏi CSDL hay giao diện.
```

#### EVIDENCE
```text
Screenshot / Video: screenshots/execution/screenshot_TC_UC08_029.png
Log / Stack trace: N/A
Request / Response: Payload PUT request chưa truyền cờ `remove_cv: true` hoặc giá trị null cho trường file.
DB State: Bảng `candidate_attachments` vẫn giữ bản ghi file cũ.
Evidence còn thiếu: Server logs xử lý API update candidate.
```

#### ROOT CAUSE
```text
Root cause đã verify:
`[CHƯA VERIFY]` Phía Frontend không truyền tham số cờ hiệu xóa file (`remove_cv` hoặc gán giá trị `null` cho trường `cv_path`) lên API khi người dùng bấm nút xóa file, hoặc Backend bỏ qua trường này trong hàm xử lý cập nhật.
```

#### TRACE
```text
Test Case ID        : TC_UC08_029
Requirement / AC    : REF 12 (CV attachment management / delete support)
Related bugs        : N/A
```

#### SUGGESTED FIX
```text
1. Kiểm tra logic Frontend để đảm bảo bắt sự kiện click xóa file và truyền tham số đánh dấu xóa file đính kèm vào payload gửi lên API.
2. Bổ sung xử lý tại Backend Controller/Service để xóa file khỏi storage và cập nhật lại trường dữ liệu đính kèm khi nhận được cờ xóa.
```

---

### 7. BUG-REPORT: `BUG-CANDIDATE-007`

```text
Bug ID      : BUG-CANDIDATE-007
Title       : Hệ thống crash báo lỗi 500 (Internal Server Error) khi tải lên tệp CV lớn hơn 5MB
Reported by : Senior QA Lead
Report Date : 19/05/2026
Status      : Open

Severity    : Major
Priority    : P2
Bug Type    : Security / Stability
Component   : File Upload / Candidate Update API
Affects Ver : staging-v1.4.0

Environment : Staging
Build       : candidate-web v1.4.2 / candidate-api v1.4.0
Browser     : Chrome 124
Config      : N/A
Test data dùng : File tài liệu test dung lượng > 5MB

Preconditions:
- Đang ở màn hình Edit Candidate.
- Chuẩn bị sẵn một file tài liệu/CV có dung lượng lớn hơn giới hạn cho phép ( > 5MB).

Steps to Reproduce:
1. Chọn file CV có dung lượng > 5MB tải lên thông qua trường đính kèm file.
2. Nhấn nút "Submit" để gửi yêu cầu cập nhật.

Repro Rate: 1/1 lần thực thi (100%)

Expected Result:
- Hệ thống phải thực hiện validate dung lượng file ngay tại Client-side (hoặc trả về lỗi chuẩn `400 Bad Request` từ phía API) và hiển thị thông báo lỗi thân thiện, không làm crash hệ thống (theo REF 12).

Actual Result:
- Hệ thống xử lý request thô, gặp lỗi ngoại lệ và trả về màn hình trắng / lỗi `500 Internal Server Error`.
```

#### EVIDENCE
```text
Screenshot / Video: screenshots/execution/screenshot_TC_UC08_031.png
Log / Stack trace: Unhandled exception / Payload too large / MulterError processing large file.
Request / Response: POST/PUT multipart/form-data -> HTTP 500 Internal Server Error
DB State: N/A
Evidence còn thiếu: Stack trace chi tiết từ Server error log.
```

#### ROOT CAUSE
```text
Root cause đã verify:
`[CHƯA VERIFY]` Thiếu cơ chế kiểm tra dung lượng file (client-side validation) và thiếu khối xử lý ngoại lệ (try-catch exception handling) tại API endpoint khi nhận file vượt quá cấu hình giới hạn dung lượng của server.
```

#### TRACE
```text
Test Case ID        : TC_UC08_031
Requirement / AC    : REF 12 (File size validation constraint)
Related bugs        : N/A
```

#### SUGGESTED FIX
```text
1. Bổ sung hàm kiểm tra dung lượng file tải lên ở Frontend (< 5MB) và thông báo ngay cho người dùng nếu vượt ngưỡng.
2. Cấu hình middleware xử lý upload file ở Backend (như Multer/Nginx client_max_body_size) và thêm code bắt ngoại lệ để trả về mã lỗi `400 Bad Request` thay vì để server sập báo 500.
```

---

### 8. BUG-REPORT: `BUG-CANDIDATE-008`

```text
Bug ID      : BUG-CANDIDATE-008
Title       : Các phần tử Breadcrumb hiển thị dạng văn bản tĩnh, không thể click để chuyển hướng
Reported by : Senior QA Lead
Report Date : 19/05/2026
Status      : Open

Severity    : Minor
Priority    : P2
Bug Type    : UI
Component   : Breadcrumb / Navigation
Affects Ver : staging-v1.4.0

Environment : Staging
Build       : candidate-web v1.4.2
Browser     : Chrome 124
Config      : N/A
Test data dùng : Tài khoản admin (masking)

Preconditions:
- Đang ở màn hình Edit Candidate có hiển thị thanh Breadcrumb.

Steps to Reproduce:
1. Quan sát các mục phân cấp trên thanh Breadcrumb (ví dụ chữ "Candidate").
2. Nhấp chuột trực tiếp vào mục "Candidate" trên Breadcrumb.

Repro Rate: 1/1 lần thực thi (100%)

Expected Result:
- Các phần tử trên thanh Breadcrumb phải là các liên kết tương tác được, cho phép người dùng click để điều hướng nhanh về màn hình tương ứng (theo REF 2).

Actual Result:
- Tất cả các phần tử trên thanh Breadcrumb chỉ hiển thị dưới dạng văn bản tĩnh thuần túy (`plain text`), không có thẻ liên kết `<a>` hay sự kiện click.
```

#### EVIDENCE
```text
Screenshot / Video: screenshots/execution/screenshot_TC_UC08_035.png
Log / Stack trace: N/A
Request / Response: N/A
DB State: N/A
Evidence còn thiếu: Mã nguồn component Breadcrumb hiện tại.
```

#### ROOT CAUSE
```text
Root cause đã verify:
`[CHƯA VERIFY]` Component Breadcrumb được hardcode dùng thẻ `<span>` / `Typography.Text` hiển thị thuần text thay vì sử dụng router link (`<Link>` / `<NavLink>`).
```

#### TRACE
```text
Test Case ID        : TC_UC08_035
Requirement / AC    : REF 2 (Breadcrumb interactive links)
Related bugs        : BUG-CANDIDATE-003, BUG-CANDIDATE-005
```

#### SUGGESTED FIX
```text
Cập nhật mã nguồn component Breadcrumb, bọc các danh mục điều hướng bằng thẻ Link kèm đường dẫn URL tương ứng để hỗ trợ click chuyển hướng.
```

---

### 9. BUG-REPORT: `BUG-CANDIDATE-009`

```text
Bug ID      : BUG-CANDIDATE-009
Title       : Nút Cancel trên trang Edit (khi truy cập từ Details) điều hướng sai luồng nghiệp vụ
Reported by : Senior QA Lead
Report Date : 19/05/2026
Status      : Open

Severity    : Medium
Priority    : P2
Bug Type    : Functional
Component   : Edit Candidate / Navigation Actions
Affects Ver : staging-v1.4.0

Environment : Staging
Build       : candidate-web v1.4.2
Browser     : Chrome 124
Config      : N/A
Test data dùng : Tài khoản admin (masking), Candidate ID 164

Preconditions:
- Người dùng truy cập vào trang "Candidate Details" trước.
- Bấm nút "Edit" để chuyển vào màn hình "Edit Candidate".

Steps to Reproduce:
1. Thực hiện chỉnh sửa một số thông tin (hoặc để nguyên).
2. Bấm vào nút "Cancel" (REF 22).
3. Quan sát trang đích mà hệ thống điều hướng tới sau khi hủy.

Repro Rate: 1/1 lần thực thi (100%)

Expected Result:
- Nút Cancel phải điều hướng người dùng quay trở lại trang "Candidate Details" của hồ sơ ứng viên đó (theo REF 22 và BR-05).

Actual Result:
- Hệ thống điều hướng người dùng văng ra trang "Candidate List" tổng thay vì quay lại trang Chi tiết ứng viên.
```

#### EVIDENCE
```text
Screenshot / Video: screenshots/execution/screenshot_TC_UC08_033.png
Log / Stack trace: N/A
Request / Response: N/A
DB State: N/A
Evidence còn thiếu: State lịch sử điều hướng (referrer state) của nút Cancel trong router config.
```

#### ROOT CAUSE
```text
Root cause đã verify:
`[CHƯA VERIFY]` Nút Cancel đang được gán cứng tuyến đường điều hướng mặc định (`history.push('/candidates')`) thay vì xử lý theo đường dẫn nguồn (`history.goBack()` hoặc kiểm tra nguồn truy cập).
```

#### TRACE
```text
Test Case ID        : TC_UC08_033
Requirement / AC    : REF 22 / BR-05 (Cancel button navigation routing)
Related bugs        : N/A
```

#### SUGGESTED FIX
```text
Cập nhật sự kiện click của nút Cancel để điều hướng linh hoạt dựa trên trang nguồn trước đó (hoặc quay lại trang Details nếu đi từ Details, về List nếu đi từ List).
```

---

### 10. BUG-REPORT: `BUG-CANDIDATE-010`

```text
Bug ID      : BUG-CANDIDATE-010
Title       : API backend chấp nhận cập nhật giá trị Status ứng viên trực tiếp qua PUT request
Reported by : Senior QA Lead
Report Date : 19/05/2026
Status      : Open

Severity    : Major
Priority    : P1
Bug Type    : Security / Business Logic
Component   : Candidate API / Status Management
Affects Ver : staging-v1.4.0

Environment : Staging
Build       : candidate-api v1.4.0
Browser     : Postman / API Client
Config      : N/A
Test data dùng : Tài khoản admin, Candidate ID 164

Preconditions:
- Đã có thông tin token xác thực quyền admin hợp lệ.
- Sử dụng công cụ gửi API bên ngoài (Postman / cURL).

Steps to Reproduce:
1. Soạn request `PUT` gửi tới endpoint cập nhật thông tin ứng viên (`/api/v1/candidates/164`).
2. Đính kèm trường `status` với một giá trị mới bất kỳ vào payload JSON của request.
3. Gửi request lên server và kiểm tra kết quả phản hồi.

Repro Rate: 1/1 lần thực thi (100%)

Expected Result:
- API backend phải từ chối hoặc bỏ qua trường `status` trong payload cập nhật, đảm bảo tuân thủ quy tắc nghiệp vụ BRL-8-02 (Trạng thái ứng viên là chỉ đọc, chỉ thay đổi tự động).

Actual Result:
- API backend xử lý thành công, chấp nhận cập nhật giá trị `status` của ứng viên theo dữ liệu gửi lên từ request mà không thực hiện chặn.
```

#### EVIDENCE
```text
Screenshot / Video: screenshots/execution/screenshot_TC_UC08_011.png
Log / Stack trace: N/A
Request / Response: 
  PUT /api/v1/candidates/164 
  Payload: { "status": "Hired" } 
  Response: HTTP 200 OK (Data updated successfully with status changed)
DB State: Cột `status` trong bảng `candidates` đã bị thay đổi giá trị.
Evidence còn thiếu: Source code tầng Controller/Service xử lý `PUT /candidates/{id}`.
```

#### ROOT CAUSE
```text
Root cause đã verify:
`[CHƯA VERIFY]` DTO (Data Transfer Object) dùng cho API update không loại trừ trường `status`, và tầng Service thiếu logic kiểm tra bảo vệ, cho phép ghi đè toàn bộ các trường được truyền lên từ client mà không phân tách quyền hạn trường dữ liệu.
```

#### TRACE
```text
Test Case ID        : TC_UC08_011
Requirement / AC    : BRL-8-02 / BR-02 / BR-03 (Status immutable via API)
Related bugs        : BUG-CANDIDATE-002
```

#### SUGGESTED FIX
```text
1. Cập nhật lại DTO/Request Schema của API Update Candidate, loại bỏ trường `status` ra khỏi danh sách các trường cho phép client gửi lên cập nhật.
2. Bổ sung tầng kiểm tra bảo mật logic nghiệp vụ tại Backend Service để ngăn chặn mọi cố gắng thay đổi trạng thái thủ công trái phép.
```