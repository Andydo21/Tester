# DANH SÁCH BUG PHÁT HIỆN THỰC TẾ (ACTUAL BUG LIST) - UC08: EDIT CANDIDATE INFORMATION

Dưới đây là danh sách chi tiết tất cả 10 lỗi thực tế phát hiện được trên môi trường Staging thông qua chạy bộ test case tự động (gồm 15 test cases thất bại).

---

## 1. BUG-ACTUAL-001: Trường Phone number bị khóa chỉ đọc (read-only/disabled), không cho phép sửa đổi thủ công

- **Mã lỗi**: `BUG-ACTUAL-001`
- **Mức độ nghiêm trọng (Severity)**: `Major`
- **Mức độ ưu tiên (Priority)**: `P1`
- **Chức năng ảnh hưởng**: Chỉnh sửa thông tin số điện thoại ứng viên
- **Mô tả ngắn**: Đặc tả yêu cầu trường "Phone number" phải cho phép người dùng chỉnh sửa thủ công (REF 10). Tuy nhiên, trên giao diện thực tế, trường này bị khóa cứng ở trạng thái chỉ đọc (read-only/disabled) làm người dùng không thể cập nhật số điện thoại.
- **Các bước tái lập**:
  1. Login vào hệ thống bằng tài khoản `admin`.
  2. Truy cập màn hình edit candidate ID 164.
  3. Cố gắng nhấp vào ô nhập "Phone number" để sửa đổi.
- **Kết quả thực tế**: Trường nhập số điện thoại bị khóa hiển thị dạng disabled/read-only, con trỏ không thể kích hoạt để gõ hay sửa ký tự.
- **Kết quả mong đợi**: Trường Phone number phải là ô nhập liệu (Textbox) cho phép người dùng chỉnh sửa bình thường.
- **Test Case phát hiện**: `TC_UC08_018`, `TC_UC08_019`, `TC_UC08_020`, `TC_UC08_021`
- **Bằng chứng (Evidence)**: `screenshots/execution/screenshot_TC_UC08_018.png`

---

## 2. BUG-ACTUAL-002: Trường Status hiển thị ở dạng dropdown cho phép chỉnh sửa trực tiếp trên giao diện

- **Mã lỗi**: `BUG-ACTUAL-002`
- **Mức độ nghiêm trọng (Severity)**: `Major`
- **Mức độ ưu tiên (Priority)**: `P1`
- **Chức năng ảnh hưởng**: Hiển thị trạng thái ứng viên
- **Mô tả ngắn**: Đặc tả yêu cầu trường "Status" phải hiển thị ở dạng chỉ đọc (Label - read-only) và không cho phép chỉnh sửa thủ công trên giao diện Edit Candidate (REF 13). Tuy nhiên, trên hệ thống thật, trường Status hiển thị dưới dạng dropdown select và cho phép người dùng thay đổi giá trị tùy ý.
- **Test Case phát hiện**: `TC_UC08_009`
- **Bằng chứng (Evidence)**: `screenshots/execution/screenshot_TC_UC08_009.png`

---

## 3. BUG-ACTUAL-003: Breadcrumb hiển thị sai cấu trúc phân cấp điều hướng khi truy cập từ màn hình chi tiết ứng viên

- **Mã lỗi**: `BUG-ACTUAL-003`
- **Mức độ nghiêm trọng (Severity)**: `Minor`
- **Mức độ ưu tiên (Priority)**: `P2`
- **Chức năng ảnh hưởng**: Giao diện điều hướng (UI Breadcrumb)
- **Mô tả ngắn**: Khi truy cập từ màn hình chi tiết ứng viên, breadcrumb hiển thị sai phân cấp chỉ gồm `Candidate > Update candidate` thay vì `Candidate > Candidate Information > View candidate information > Edit candidate information` như thiết kế nghiệp vụ (REF 2).
- **Test Case phát hiện**: `TC_UC08_034`
- **Bằng chứng (Evidence)**: `screenshots/execution/screenshot_TC_UC08_034.png`

---

## 4. BUG-ACTUAL-004: Trường Email bị khóa chỉ đọc (read-only/disabled), không cho phép sửa đổi thủ công

- **Mã lỗi**: `BUG-ACTUAL-004`
- **Mức độ nghiêm trọng (Severity)**: `Major`
- **Mức độ ưu tiên (Priority)**: `P1`
- **Chức năng ảnh hưởng**: Chỉnh sửa thông tin email ứng viên
- **Mô tả ngắn**: Đặc tả yêu cầu trường "Email" phải cho phép người dùng chỉnh sửa thủ công (REF 6). Tuy nhiên, trên giao diện thực tế, trường này bị khóa cứng ở trạng thái chỉ đọc (read-only/disabled) làm người dùng không thể cập nhật email.
- **Các bước tái lập**:
  1. Login vào hệ thống bằng tài khoản `admin`.
  2. Truy cập màn hình **Edit Candidate** của bản ghi ID `164`.
  3. Thao tác click vào ô nhập liệu của trường **Email**.
- **Kết quả thực tế**: Trường nhập email bị khóa hiển thị dạng disabled/read-only, con trỏ không thể kích hoạt để gõ hay sửa ký tự.
- **Kết quả mong đợi**: Trường Email phải là ô nhập liệu (Textbox) cho phép người dùng chỉnh sửa bình thường.
- **Test Case phát hiện**: `TC_UC08_015`, `TC_UC08_016`, `TC_UC08_017`
- **Bằng chứng (Evidence)**: `screenshots/execution/screenshot_TC_UC08_015.png`

---

## 5. BUG-ACTUAL-005: Breadcrumb hiển thị sai cấu trúc phân cấp điều hướng khi truy cập từ màn hình danh sách ứng viên

- **Mã lỗi**: `BUG-ACTUAL-005`
- **Mức độ nghiêm trọng (Severity)**: `Minor`
- **Mức độ ưu tiên (Priority)**: `P2`
- **Chức năng ảnh hưởng**: Giao diện điều hướng (UI Breadcrumb)
- **Mô tả ngắn**: Khi người dùng điều hướng vào màn hình **Edit Candidate** trực tiếp từ trang danh sách ứng viên (`Candidate List`), thanh Breadcrumb hiển thị sai cấu trúc phân cấp so với tài liệu mô tả yêu cầu nghiệp vụ (REF 2).
- **Test Case phát hiện**: `TC_UC08_036`
- **Bằng chứng (Evidence)**: `screenshots/execution/screenshot_TC_UC08_036.png`

---

## 6. BUG-ACTUAL-006: Không xóa được tệp CV hiện tại bằng nút gỡ/xóa file trong chức năng chỉnh sửa

- **Mã lỗi**: `BUG-ACTUAL-006`
- **Mức độ nghiêm trọng (Severity)**: `Major`
- **Mức độ ưu tiên (Priority)**: `P1`
- **Chức năng ảnh hưởng**: Chỉnh sửa tệp CV đính kèm (CV attachment)
- **Mô tả ngắn**: Khi chỉnh sửa hồ sơ ứng viên, hệ thống hiển thị tệp CV hiện tại kèm nút để gỡ/xóa file. Tuy nhiên, khi người dùng bấm nút xóa file và nhấn Submit, hệ thống vẫn giữ nguyên file CV cũ trong cơ sở dữ liệu và hiển thị lại ở màn hình chi tiết, không thực hiện cập nhật về trạng thái trống (không đính kèm CV) theo ý muốn người dùng.
- **Test Case phát hiện**: `TC_UC08_029`
- **Bằng chứng (Evidence)**: `screenshots/execution/screenshot_TC_UC08_029.png`

---

## 7. BUG-ACTUAL-007: Hệ thống crash báo lỗi 500 (Internal Server Error) khi tải lên tệp CV lớn hơn 5MB

- **Mã lỗi**: `BUG-ACTUAL-007`
- **Mức độ nghiêm trọng (Severity)**: `Major`
- **Mức độ ưu tiên (Priority)**: `P2`
- **Chức năng ảnh hưởng**: Kiểm tra kích thước tệp CV đính kèm
- **Mô tả ngắn**: Hệ thống không validate dung lượng file đính kèm trước khi tải lên, dẫn đến việc khi chọn file CV lớn hơn 5MB và nhấn Submit, hệ thống crash và hiển thị trang lỗi 500 (Internal Server Error) thay vì chặn lại và báo lỗi validation chuẩn.
- **Test Case phát hiện**: `TC_UC08_031`
- **Bằng chứng (Evidence)**: `screenshots/execution/screenshot_TC_UC08_031.png`

---

## 8. BUG-ACTUAL-008: Các phần tử Breadcrumb chỉ hiển thị dưới dạng văn bản tĩnh, không thể click để chuyển hướng

- **Mã lỗi**: `BUG-ACTUAL-008`
- **Mức độ nghiêm trọng (Severity)**: `Minor`
- **Mức độ ưu tiên (Priority)**: `P2`
- **Chức năng ảnh hưởng**: Điều hướng Breadcrumb
- **Mô tả ngắn**: Theo đặc tả, người dùng phải nhấp được vào các link danh mục trên thanh Breadcrumb (ví dụ: Candidate) để chuyển hướng nhanh về màn hình danh sách (REF 2). Tuy nhiên, trên giao diện thực tế, tất cả các phần tử trên thanh Breadcrumb chỉ là văn bản tĩnh (plain text), không chứa thẻ liên kết `<a>` hay sự kiện click chuyển hướng.
- **Test Case phát hiện**: `TC_UC08_035`
- **Bằng chứng (Evidence)**: `screenshots/execution/screenshot_TC_UC08_035.png`

---

## 9. BUG-ACTUAL-009: Nút Cancel trên trang Edit (khi vào từ Details) điều hướng sai luồng nghiệp vụ

- **Mã lỗi**: `BUG-ACTUAL-009`
- **Mức độ nghiêm trọng (Severity)**: `Medium`
- **Mức độ ưu tiên (Priority)**: `P2`
- **Chức năng ảnh hưởng**: Luồng chuyển hướng của nút Cancel
- **Mô tả ngắn**: Khi người dùng đi từ trang "Candidate Details" vào "Edit Candidate", sau đó bấm nút "Cancel", hệ thống chuyển hướng người dùng về trang "Candidate List" thay vì quay về trang "Candidate Details" như thiết kế nghiệp vụ (REF 22).
- **Test Case phát hiện**: `TC_UC08_033`
- **Bằng chứng (Evidence)**: `screenshots/execution/screenshot_TC_UC08_033.png`

---

## 10. BUG-ACTUAL-010: API backend chấp nhận cập nhật giá trị Status ứng viên trực tiếp qua PUT request

- **Mã lỗi**: `BUG-ACTUAL-010`
- **Mức độ nghiêm trọng (Severity)**: `Major`
- **Mức độ ưu tiên (Priority)**: `P1`
- **Chức năng ảnh hưởng**: Bảo mật dữ liệu API Status
- **Mô tả ngắn**: Backend không có cơ chế bảo vệ và kiểm tra quyền hạn đối với trường Status khi nhận PUT request. API chấp nhận cập nhật trực tiếp giá trị Status gửi lên từ request, vi phạm quy định nghiệp vụ trạng thái ứng viên phải là chỉ đọc và chỉ thay đổi tự động bởi hệ thống (BRL-8-02).
- **Test Case phát hiện**: `TC_UC08_011`
- **Bằng chứng (Evidence)**: `screenshots/execution/screenshot_TC_UC08_011.png`
