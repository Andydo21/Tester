Dưới đây là **Báo cáo Phân tích Lỗi (Root Cause Analysis - Giai đoạn A)** dựa trên 10 lỗi thực tế phát hiện được (`BUG-ACTUAL-001` đến `BUG-ACTUAL-010`) đối với Use Case **UC08 - Edit Candidate**, tuân thủ tuyệt đối góc nhìn **Kiểm thử hộp đen (Black-box Testing)** và các quy tắc bắt buộc.

---

# BÁO CÁO PHÂN TÍCH LỖI (ROOT CAUSE ANALYSIS - GIAI ĐOẠN A)
**Use Case**: UC08 - Edit Candidate (Anonymized)  
**Môi trường thực thi**: Staging (`http://ec2-15-134-127-135.ap-southeast-2.compute.amazonaws.com/candidates/edit/164`)  
**Trình duyệt / OS**: Chrome v118.0.5993.89 / Windows 11  

---

## 1. PHÂN TÍCH LỖI: `BUG-ACTUAL-001`

- **Dòng sự kiện lỗi (Timeline)**:
  1. User truy cập màn hình Edit Candidate (ID 164) với tư cách là `admin`.
  2. User tương tác với trường "Phone number" (REF 10) nhằm kiểm tra định dạng và nhập liệu.
  3. UI không cho phép kích hoạt con trỏ chuột hoặc nhập ký tự, hiển thị trạng thái disabled/read-only trực tiếp trên giao diện màn hình.
- **Phân loại lỗi (Bug Classification)**: 
  - Loại lỗi: Functional Bug (Lỗi chức năng giao diện so với đặc tả).
  - Tầng hệ thống (Layer): Frontend UI (Lỗi render thuộc tính thành phần ô nhập liệu).
- **Đánh giá tác động (Impact Assessment)**: Nghiêm trọng (`Major`). Người dùng hoàn toàn không thể cập nhật, bổ sung hay chỉnh sửa số điện thoại của hồ sơ ứng viên trên hệ thống, vi phạm trực tiếp đặc tả REF 10 và chặn đứng luồng nghiệp vụ bảo trì dữ liệu liên lạc.
- **Truy vết kiểm thử (Traceability)**: Mapping chính xác với Test Case ID: `TC_UC08_018`, `TC_UC08_019`, `TC_UC08_020`, `TC_UC08_021`.
- **Bằng chứng còn thiếu để phân tích sâu hơn**: 
  - DOM Inspector snippet của trường Phone number tại thời điểm chạy trang (kiểm tra thuộc tính `disabled` hoặc `read-only` được gắn tĩnh hay động).
  - Network payload response từ API GET candidate detail (kiểm tra xem dữ liệu phone trả về có bị định nghĩa dạng khóa không).

---

## 2. PHÂN TÍCH LỖI: `BUG-ACTUAL-002`

- **Dòng sự kiện lỗi (Timeline)**:
  1. User truy cập màn hình Edit Candidate.
  2. Quan sát khu vực hiển thị trạng thái ứng viên (REF 13).
  3. Hệ thống hiển thị trường "Status" dưới dạng ô lựa chọn dạng thả xuống (Dropdown Select) thay vì nhãn tĩnh (Label).
- **Phân loại lỗi (Bug Classification)**:
  - Loại lỗi: UI/UX & Requirement Mismatch Bug (Sai lệch giao diện và ràng buộc nghiệp vụ).
  - Tầng hệ thống (Layer): Frontend UI Component.
- **Đánh giá tác động (Impact Assessment)**: Nghiêm trọng (`Major`). Vi phạm trực tiếp Business Rule `BR-02` ("Status is not editable by the user") và đặc tả REF 13. Tạo rủi ro nghiệp vụ lớn khi người dùng có thể tự ý thay đổi trạng thái hồ sơ trái quy trình quy định.
- **Truy vết kiểm thử (Traceability)**: Mapping chính xác với Test Case ID: `TC_UC08_009`.
- **Bằng chứng còn thiếu để phân tích sâu hơn**:
  - DOM structure của component Status trên màn hình Edit.
  - UI component mapping config (kiểm tra xem lập trình viên sử dụng nhầm `Select` component thay cho `Label`/`Badge` component).

---

## 3. PHÂN TÍCH LỖI: `BUG-ACTUAL-003`

- **Dòng sự kiện lỗi (Timeline)**:
  1. User ở màn hình chi tiết ứng viên (`Candidate Details`), nhấp vào nút **Edit**.
  2. Chuyển hướng sang màn hình Edit Candidate.
  3. Quan sát thanh điều hướng Breadcrumb ở phía trên màn hình.
  4. Hệ thống hiển thị chuỗi phân cấp sai lệch so với chuẩn thiết kế.
- **Phân loại lỗi (Bug Classification)**:
  - Loại lỗi: UI / Navigation Bug (Lỗi giao diện điều hướng).
  - Tầng hệ thống (Layer): Frontend Routing / Breadcrumb Component.
- **Đánh giá tác động (Impact Assessment)**: Nhỏ (`Minor`). Ảnh hưởng đến trải nghiệm người dùng, gây khó khăn trong việc nhận diện vị trí hiện tại trên hệ thống nhưng không làm gián đoạn luồng dữ liệu nghiệp vụ chính.
- **Truy vết kiểm thử (Traceability)**: Mapping chính xác với Test Case ID: `TC_UC08_034`.
- **Bằng chứng còn thiếu để phân tích sâu hơn**:
  - Console log hoặc router state hiện tại khi chuyển trang từ Detail sang Edit.
  - Breadcrumb configuration props được truyền vào từ trang Detail.

---

## 4. PHÂN TÍCH LỖI: `BUG-ACTUAL-004`

- **Dòng sự kiện lỗi (Timeline)**:
  1. User truy cập màn hình Edit Candidate (ID 164).
  2. Thao tác nhấp chuột vào ô nhập liệu của trường "Email" (REF 6).
  3. Giao diện từ chối nhận focus, trường hiển thị trạng thái bị khóa cứng (read-only/disabled).
- **Phân loại lỗi (Bug Classification)**:
  - Loại lỗi: Functional Bug (Lỗi chức năng hiển thị/tương tác form).
  - Tầng hệ thống (Layer): Frontend UI.
- **Đánh giá tác động (Impact Assessment)**: Nghiêm trọng (`Major`). Ngăn cản hoàn toàn việc cập nhật địa chỉ email liên lạc của ứng viên, vi phạm đặc tả REF 6 và làm thất bại các kịch bản kiểm thử validation định dạng/trùng lặp email.
- **Truy vết kiểm thử (Traceability)**: Mapping chính xác với Test Case ID: `TC_UC08_015`, `TC_UC08_016`, `TC_UC08_017`.
- **Bằng chứng còn thiếu để phân tích sâu hơn**:
  - DOM Inspector element attribute tại trường Email.
  - Mẫu cấu hình form schema khởi tạo trường Email trên giao diện.

---

## 5. PHÂN TÍCH LỖI: `BUG-ACTUAL-005`

- **Dòng sự kiện lỗi (Timeline)**:
  1. User ở màn hình danh sách ứng viên (`Candidate List`), click nút **Edit** trên một bản ghi.
  2. Màn hình Edit Candidate tải xong.
  3. Quan sát cấu trúc thanh Breadcrumb hiển thị phía trên.
  4. Cấu trúc hiển thị phân cấp không đúng với chuẩn đặc tả REF 2.
- **Phân loại lỗi (Bug Classification)**:
  - Loại lỗi: UI / Navigation Bug.
  - Tầng hệ thống (Layer): Frontend Routing.
- **Đánh giá tác động (Impact Assessment)**: Nhỏ (`Minor`). Ảnh hưởng thẩm mỹ và tính nhất quán của hệ thống điều hướng giao diện.
- **Truy vết kiểm thử (Traceability)**: Mapping chính xác với Test Case ID: `TC_UC08_036`.
- **Bằng chứng còn thiếu để phân tích sâu hơn**:
  - Breadcrumb router path mapping table trên Frontend.

---

## 6. PHÂN TÍCH LỖI: `BUG-ACTUAL-006`

- **Dòng sự kiện lỗi (Timeline)**:
  1. User mở màn hình Edit Candidate có sẵn tệp CV đính kèm.
  2. User nhấp vào nút/icon gỡ bỏ (remove) tệp CV hiện tại.
  3. Giao diện ghi nhận thao tác xóa và hiển thị trạng thái trống trên màn hình.
  4. User bấm nút **Submit**.
  5. Hệ thống điều hướng về danh sách/chi tiết, kiểm tra cơ sở dữ liệu/giao diện thấy tệp CV cũ vẫn tồn tại nguyên vẹn.
- **Phân loại lỗi (Bug Classification)**:
  - Loại lỗi: Functional Bug (Lỗi xử lý dữ liệu khi submit form).
  - Tầng hệ thống (Layer): Frontend State Management / API Submission Payload.
- **Đánh giá tác động (Impact Assessment)**: Nghiêm trọng (`Major`). Người dùng không thể làm sạch hoặc gỡ bỏ tệp CV đính kèm cũ khi cập nhật hồ sơ ứng viên, gây sai lệch thông tin hồ sơ lưu trữ.
- **Truy vết kiểm thử (Traceability)**: Mapping chính xác với Test Case ID: `TC_UC08_029`.
- **Bằng chứng còn thiếu để phân tích sâu hơn**:
  - Network Request Payload gửi đi khi bấm Submit (kiểm tra trường dữ liệu file CV có được đính kèm cờ xóa `null`/`delete=true` hay bị bỏ qua không).
  - Browser Network tab xem multipart/form-data request.

---

## 7. PHÂN TÍCH LỖI: `BUG-ACTUAL-007`

- **Dòng sự kiện lỗi (Timeline)**:
  1. User ở màn hình Edit Candidate.
  2. Chọn tải lên tệp CV có dung lượng lớn hơn 5MB (REF 12).
  3. Nhấn nút **Submit**.
  4. Giao diện chuyển hướng đến trang trắng hoặc hiển thị thông báo lỗi hệ thống `500 Internal Server Error`.
- **Phân loại lỗi (Bug Classification)**:
  - Loại lỗi: Exception Handling / Validation Bug (Lỗi thiếu kiểm tra kích thước file phía client/server dẫn đến sập request).
  - Tầng hệ thống (Layer): Backend API / Server Storage Service.
- **Đánh giá tác động (Impact Assessment)**: Nghiêm trọng (`Major`). Việc thiếu cơ chế chặn (client-side/server-side validation) dung lượng tệp dẫn đến ngoại lệ chưa được bắt (unhandled exception), làm crash xử lý phía server và trả về lỗi 500 ảnh hưởng trải nghiệm người dùng.
- **Truy vết kiểm thử (Traceability)**: Mapping chính xác với Test Case ID: `TC_UC08_031`.
- **Bằng chứng còn thiếu để phân tích sâu hơn**:
  - Network Response Body khi xảy ra lỗi 500 (xem stack trace chi tiết từ server trả về).
  - Server Application Logs tại thời điểm request upload file lớn hơn 5MB được gửi lên.

---

## 8. PHÂN TÍCH LỖI: `BUG-ACTUAL-008`

- **Dòng sự kiện lỗi (Timeline)**:
  1. User truy cập màn hình Edit Candidate.
  2. Di chuyển con trỏ chuột và nhấp vào các liên kết phân cấp trên thanh Breadcrumb (ví dụ: liên kết trỏ về Candidate list).
  3. Các phần tử chỉ hiển thị dưới dạng chữ thuần túy (plain text), không kích hoạt sự kiện điều hướng hoặc chuyển trang.
- **Phân loại lỗi (Bug Classification)**:
  - Loại lỗi: UI / Usability Bug.
  - Tầng hệ thống (Layer): Frontend Component (Breadcrumb Link wrapper).
- **Đánh giá tác động (Impact Assessment)**: Nhỏ (`Minor`). Làm giảm tính năng tiện ích của Breadcrumb, buộc người dùng phải dùng nút Cancel hoặc menu chính thay vì click nhanh trên đường dẫn phân cấp.
- **Truy vết kiểm thử (Traceability)**: Mapping chính xác với Test Case ID: `TC_UC08_035`.
- **Bằng chứng còn thiếu để phân tích sâu hơn**:
  - DOM element inspection của Breadcrumb component (kiểm tra thiếu thẻ `<a>` hoặc sự kiện `onClick`).

---

## 9. PHÂN TÍCH LỖI: `BUG-ACTUAL-009`

- **Dòng sự kiện lỗi (Timeline)**:
  1. User truy cập màn hình Edit Candidate xuất phát từ màn hình Chi tiết ứng viên (`Candidate Details`).
  2. Thực hiện thay đổi một số thông tin trên form.
  3. Nhấn nút **Cancel** (REF 22).
  4. Hệ thống điều hướng người dùng về màn hình Danh sách ứng viên (`Candidate List`) thay vì quay lại màn hình Chi tiết.
- **Phân loại lỗi (Bug Classification)**:
  - Loại lỗi: Workflow / Navigation Routing Bug (Sai luồng điều hướng nghiệp vụ).
  - Tầng hệ thống (Layer): Frontend Router / Navigation Handler.
- **Đánh giá tác động (Impact Assessment)**: Trung bình (`Medium`). Vi phạm luồng trải nghiệm người dùng khi đi từ màn hình chi tiết, buộc người dùng phải tìm lại bản ghi từ danh sách nếu muốn xem lại chi tiết sau khi hủy chỉnh sửa.
- **Truy vết kiểm thử (Traceability)**: Mapping chính xác với Test Case ID: `TC_UC08_033`.
- **Bằng chứng còn thiếu để phân tích sâu hơn**:
  - Frontend Route State / History stack (kiểm tra cơ chế lưu `referrer` hoặc `previous path` khi truyền tham số mở trang Edit).

---

## 10. PHÂN TÍCH LỖI: `BUG-ACTUAL-010`

- **Dòng sự kiện lỗi (Timeline)**:
  1. User sử dụng công cụ gửi request độc lập (hoặc chỉnh sửa payload trực tiếp) gửi một PUT request lên API cập nhật ứng viên kèm theo trường `status` bị thay đổi giá trị.
  2. Server tiếp nhận request và phản hồi thành công (HTTP 200/204), cập nhật trạng thái mới của ứng viên vào cơ sở dữ liệu.
- **Phân loại lỗi (Bug Classification)**:
  - Loại lỗi: Security & Business Logic Validation Bug (Lỗi thiếu kiểm tra phân quyền và ràng buộc dữ liệu tại API).
  - Tầng hệ thống (Layer): Backend API / Data Controller.
- **Đánh giá tác động (Impact Assessment)**: Nghiêm trọng (`Major`). Lỗ hổng bảo mật/nghiệp vụ nghiêm trọng cho phép bên thứ ba hoặc người dùng có can thiệp kỹ thuật tự ý đổi trạng thái hồ sơ ứng viên qua API, vi phạm quy tắc `BR-02` và `BR-03`.
- **Truy vết kiểm thử (Traceability)**: Mapping chính xác với Test Case ID: `TC_UC08_011`.
- **Bằng chứng còn thiếu để phân tích sâu hơn**:
  - API Request/Response Payload chi tiết của PUT request cập nhật.
  - Swagger Documentation / API Endpoint Specification của chức năng Edit Candidate.
  - Backend API Gateway / Controller logs ghi nhận request xử lý trường status.