# BÁO CÁO PHÂN TÍCH LỖI (ROOT CAUSE ANALYSIS) - GIAI ĐOẠN A
## UC08: EDIT CANDIDATE INFORMATION

---

### BUG-ACTUAL-001: Trường Phone number bị khóa chỉ đọc (read-only/disabled), không cho phép sửa đổi thủ công

1. **Dòng sự kiện lỗi (Timeline)**:
   - User đăng nhập thành công vào hệ thống với tài khoản `admin`.
   - User truy cập vào màn hình Edit Candidate của bản ghi `164` (URL: `http://ec2-15-134-127-135.ap-southeast-2.compute.amazonaws.com/candidates/edit/164`).
   - User thực hiện thao tác kiểm thử các Test Case `TC_UC08_018`, `TC_UC08_019`, `TC_UC08_020`, `TC_UC08_021`.
   - Kết quả thực tế ghi nhận: Trường nhập liệu "Phone number" (REF 10) bị khóa ở trạng thái `read-only/disabled`, không cho phép người dùng click và nhập/sửa đổi giá trị.

2. **Phân loại lỗi (Bug Classification)**:
   - **Category**: Functional Bug (Lỗi chức năng UI/Frontend binding).
   - **Layer**: Frontend (Client-side rendering / Form control attribute configuration).

3. **Đánh giá tác động (Impact Assessment)**:
   - **Mức độ nghiêm trọng (Severity)**: `Major`
   - **Tác động nghiệp vụ**: Người dùng không thể cập nhật hoặc chỉnh sửa số điện thoại của ứng viên, làm sai lệch luồng nghiệp vụ cốt lõi của tính năng Edit Candidate (BR-01 / REF 10).

4. **Truy vết kiểm thử (Traceability)**:
   - **Test Case ID**: `TC_UC08_018`, `TC_UC08_019`, `TC_UC08_020`, `TC_UC08_021`
   - **Repro Rate**: 4/4 lần thực thi (100% - Theo Execution Log).

5. **Bằng chứng còn thiếu để phân tích sâu hơn**:
   - Console log của trình duyệt (Browser console errors) tại thời điểm render form Edit.
   - API response của dữ liệu Candidate detail (GET `/candidates/164`) để xác định xem trường `phone` có đang bị thiếu hoặc gán thuộc tính `disabled: true` từ phía backend trả về hay không.

---

### BUG-ACTUAL-002: Trường Status hiển thị ở dạng dropdown cho phép chỉnh sửa trực tiếp trên giao diện

1. **Dòng sự kiện lỗi (Timeline)**:
   - User truy cập màn hình Edit Candidate (`164`).
   - User thực hiện kiểm tra `TC_UC08_009` (Quan sát trường Status trên giao diện).
   - Kết quả thực tế ghi nhận: Trường "Status" (REF 13) thay vì hiển thị ở dạng nhãn chỉ đọc (Label / Read-only) theo đúng quy tắc nghiệp vụ, lại hiển thị dưới dạng điều khiển `select dropdown`, cho phép người dùng click và thay đổi giá trị trực tiếp trên UI.

2. **Phân loại lỗi (Bug Classification)**:
   - **Category**: Functional Bug (Lỗi vi phạm đặc tả giao diện & quy tắc nghiệp vụ).
   - **Layer**: Frontend (UI Component implementation).

3. **Đánh giá tác động (Impact Assessment)**:
   - **Mức độ nghiêm trọng (Severity)**: `Major`
   - **Tác động nghiệp vụ**: Vi phạm trực tiếp Business Rule `BR-02` (Status is not editable by the user) và mô tả giao diện `REF 13`, tạo rủi ro người dùng thay đổi trạng thái ứng viên thủ công sai quy trình.

4. **Truy vết kiểm thử (Traceability)**:
   - **Test Case ID**: `TC_UC08_009`
   - **Repro Rate**: 1/1 lần thực thi (100% - Theo Execution Log).

5. **Bằng chứng còn thiếu để phân tích sâu hơn**:
   - Mã nguồn component React/Vue/Angular render trường Status xem có bị gán nhầm kiểu `<select>` thay vì `<label>` hay không.

---

### BUG-ACTUAL-003: Breadcrumb hiển thị sai cấu trúc phân cấp điều hướng khi truy cập từ màn hình chi tiết ứng viên

1. **Dòng sự kiện lỗi (Timeline)**:
   - User đứng ở trang Candidate Details, bấm nút "Edit" để chuyển vào màn hình Edit Candidate (`TC_UC08_034`).
   - User quan sát thanh Breadcrumb phía trên màn hình.
   - Kết quả thực tế ghi nhận: Breadcrumb hiển thị sai cấu trúc phân cấp (chỉ hiển thị `Candidate > Update candidate`) so với đặc tả thiết kế (`Candidate > Candidate Information > View Candidate information > Edit candidate information`).

2. **Phân loại lỗi (Bug Classification)**:
   - **Category**: UI/UX Bug (Lỗi giao diện điều hướng).
   - **Layer**: Frontend (Breadcrumb component routing context).

3. **Đánh giá tác động (Impact Assessment)**:
   - **Mức độ nghiêm trọng (Severity)**: `Minor`
   - **Tác động nghiệp vụ**: Gây khó khăn cho người dùng trong việc nhận diện vị trí hiện tại trên hệ thống và làm sai lệch tiêu chuẩn giao diện UI đã thiết kế (REF 2).

4. **Truy vết kiểm thử (Traceability)**:
   - **Test Case ID**: `TC_UC08_034`
   - **Repro Rate**: 1/1 lần thực thi (100% - Theo Execution Log).

5. **Bằng chứng còn thiếu để phân tích sâu hơn**:
   - Route state history parameter được truyền từ trang Candidate Details sang trang Edit Candidate.

---

### BUG-ACTUAL-004: Trường Email bị khóa chỉ đọc (read-only/disabled), không cho phép sửa đổi thủ công

1. **Dòng sự kiện lỗi (Timeline)**:
   - User đăng nhập hệ thống và truy cập màn hình Edit Candidate (`164`).
   - User thực hiện các Test Case `TC_UC08_015`, `TC_UC08_016`, `TC_UC08_017`.
   - Kết quả thực tế ghi nhận: Trường nhập liệu "Email" (REF 6) bị khóa ở trạng thái `read-only/disabled`, người dùng không thể tương tác gõ hoặc chỉnh sửa thông tin email.

2. **Phân loại lỗi (Bug Classification)**:
   - **Category**: Functional Bug (Lỗi chức năng UI/Frontend binding).
   - **Layer**: Frontend (Form control attribute configuration).

3. **Đánh giá tác động (Impact Assessment)**:
   - **Mức độ nghiêm trọng (Severity)**: `Major`
   - **Tác động nghiệp vụ**: Ngăn cản người dùng cập nhật thông tin email của ứng viên theo đúng yêu cầu nghiệp vụ tại REF 6 và BR-01.

4. **Truy vết kiểm thử (Traceability)**:
   - **Test Case ID**: `TC_UC08_015`, `TC_UC08_016`, `TC_UC08_017`
   - **Repro Rate**: 3/3 lần thực thi (100% - Theo Execution Log).

5. **Bằng chứng còn thiếu để phân tích sâu hơn**:
   - Khảo sát cấu hình thuộc tính của trường Email trong tệp Schema/Form Template phía frontend.

---

### BUG-ACTUAL-005: Breadcrumb hiển thị sai cấu trúc phân cấp điều hướng khi truy cập từ màn hình danh sách ứng viên

1. **Dòng sự kiện lỗi (Timeline)**:
   - User đứng ở trang Candidate List, bấm nút "Edit" trên dòng ứng viên (`TC_UC08_036`).
   - User quan sát thanh Breadcrumb trên màn hình Edit Candidate.
   - Kết quả thực tế ghi nhận: Breadcrumb hiển thị sai cấu trúc phân cấp so với yêu cầu kỹ thuật/nghiệp vụ định nghĩa tại REF 2.

2. **Phân loại lỗi (Bug Classification)**:
   - **Category**: UI/UX Bug (Lỗi giao diện điều hướng).
   - **Layer**: Frontend (Breadcrumb component logic).

3. **Đánh giá tác động (Impact Assessment)**:
   - **Mức độ nghiêm trọng (Severity)**: `Minor`
   - **Tác động nghiệp vụ**: Sai lệch hiển thị giao diện điều hướng hệ thống (REF 2), ảnh hưởng đến trải nghiệm người dùng.

4. **Truy vết kiểm thử (Traceability)**:
   - **Test Case ID**: `TC_UC08_036`
   - **Repro Rate**: 1/1 lần thực thi (100% - Theo Execution Log).

5. **Bằng chứng còn thiếu để phân tích sâu hơn**:
   - Tham số đường dẫn (URL parameters / Router state) khi điều hướng từ Candidate List.

---

### BUG-ACTUAL-006: Không xóa được tệp CV hiện tại bằng nút gỡ/xóa file trong chức năng chỉnh sửa

1. **Dòng sự kiện lỗi (Timeline)**:
   - User truy cập màn hình Edit Candidate và thực hiện Test Case `TC_UC08_029`.
   - User click vào nút/icon gỡ bỏ/xóa tệp CV hiện tại trên giao diện, sau đó nhấn nút "Submit".
   - Kết quả thực tế ghi nhận: Hệ thống báo cập nhật thành công nhưng tệp CV cũ không bị xóa bỏ khỏi cơ sở dữ liệu/giao diện chi tiết mà vẫn giữ nguyên trạng thái cũ.

2. **Phân loại lỗi (Bug Classification)**:
   - **Category**: Functional Bug (Lỗi xử lý logic cập nhật dữ liệu đính kèm).
   - **Layer**: Full-stack (Frontend không bắn cờ xóa file / Backend không xử lý tham số xóa tệp đính kèm).

3. **Đánh giá tác động (Impact Assessment)**:
   - **Mức độ nghiêm trọng (Severity)**: `Major`
   - **Tác động nghiệp vụ**: Người dùng không thể gỡ bỏ tài liệu CV không còn phù hợp của ứng viên, vi phạm mô tả chức năng REF 12.

4. **Truy vết kiểm thử (Traceability)**:
   - **Test Case ID**: `TC_UC08_029`
   - **Repro Rate**: 1/1 lần thực thi (100% - Theo Execution Log).

5. **Bằng chứng còn thiếu để phân tích sâu hơn**:
   - Payload của request PUT gửi lên server khi bấm Submit sau khi xóa file CV (kiểm tra xem trường `cv_attachment` có được truyền giá trị `null`/`empty` hay không).
   - Server logs xử lý API update candidate.

---

### BUG-ACTUAL-007: Hệ thống crash báo lỗi 500 (Internal Server Error) khi tải lên tệp CV lớn hơn 5MB

1. **Dòng sự kiện lỗi (Timeline)**:
   - User truy cập màn hình Edit Candidate và thực hiện Test Case `TC_UC08_031`.
   - User chọn một tệp CV đính kèm có kích thước lớn hơn 5MB và nhấn "Submit".
   - Kết quả thực tế ghi nhận: Thay vì chặn lại ở client hoặc trả về lỗi validation chuẩn (ví dụ 400 Bad Request), hệ thống xử lý request và trả về lỗi `500 Internal Server Error`, dẫn đến màn hình bị crash/lỗi hệ thống.

2. **Phân loại lỗi (Bug Classification)**:
   - **Category**: Error Handling / System Stability Bug.
   - **Layer**: Backend / Server Infrastructure (Thiếu cơ chế validate dung lượng file upload và xử lý ngoại lệ upload).

3. **Đánh giá tác động (Impact Assessment)**:
   - **Mức độ nghiêm trọng (Severity)**: `Major`
   - **Tác động nghiệp vụ**: Gây gián đoạn trải nghiệm người dùng, tiềm ẩn rủi ro treo hệ thống hoặc tràn bộ nhớ server khi người dùng tải lên file có dung lượng lớn (REF 12).

4. **Truy vết kiểm thử (Traceability)**:
   - **Test Case ID**: `TC_UC08_031`
   - **Repro Rate**: 1/1 lần thực thi (100% - Theo Execution Log).

5. **Bằng chứng còn thiếu để phân tích sâu hơn**:
   - Stack trace lỗi 500 từ Server error log (Node.js/Java/Python log).
   - Cấu hình giới hạn dung lượng tối đa cho phép tải lên trên Nginx/Apache/Application Server (ví dụ: `client_max_body_size`).

---

### BUG-ACTUAL-008: Các phần tử Breadcrumb chỉ hiển thị dưới dạng văn bản tĩnh, không thể click để chuyển hướng

1. **Dòng sự kiện lỗi (Timeline)**:
   - User đang ở màn hình Edit Candidate và thực hiện Test Case `TC_UC08_035`.
   - User nhấp chuột vào liên kết Candidate list trên thanh Breadcrumb.
   - Kết quả thực tế ghi nhận: Các phần tử trên Breadcrumb hiển thị dạng text tĩnh thuần túy (`plain text`), không chứa thẻ liên kết (`<a>`) hoặc sự kiện click để điều hướng về trang tương ứng.

2. **Phân loại lỗi (Bug Classification)**:
   - **Category**: UI/UX Bug.
   - **Layer**: Frontend (Breadcrumb component markup).

3. **Đánh giá tác động (Impact Assessment)**:
   - **Mức độ nghiêm trọng (Severity)**: `Minor`
   - **Tác động nghiệp vụ**: Giảm tính tiện dụng của hệ thống, vi phạm yêu cầu điều hướng nhanh của Breadcrumb (REF 2).

4. **Truy vết kiểm thử (Traceability)**:
   - **Test Case ID**: `TC_UC08_035`
   - **Repro Rate**: 1/1 lần thực thi (100% - Theo Execution Log).

5. **Bằng chứng còn thiếu để phân tích sâu hơn**:
   - Mã nguồn component Breadcrumb hiện tại của dự án.

---

### BUG-ACTUAL-009: Nút Cancel trên trang Edit (khi vào từ Details) điều hướng sai luồng nghiệp vụ

1. **Dòng sự kiện lỗi (Timeline)**:
   - User truy cập màn hình Edit Candidate xuất phát từ trang Candidate Details (`TC_UC08_033`).
   - User chỉnh sửa thông tin và bấm nút "Cancel" (REF 22).
   - Kết quả thực tế ghi nhận: Hệ thống điều hướng người dùng về trang Candidate List thay vì quay lại trang Candidate Details như thiết kế nghiệp vụ yêu cầu.

2. **Phân loại lỗi (Bug Classification)**:
   - **Category**: Functional Bug (Lỗi luồng điều hướng - Navigation logic).
   - **Layer**: Frontend (Router back/cancel handling).

3. **Đánh giá tác động (Impact Assessment)**:
   - **Mức độ nghiêm trọng (Severity)**: `Medium`
   - **Tác động nghiệp vụ**: Gây bất tiện cho người dùng khi đang xem chi tiết hồ sơ, bấm sửa nhưng hủy lại bị đẩy ra trang danh sách tổng, vi phạm BR-05 / REF 22.

4. **Truy vết kiểm thử (Traceability)**:
   - **Test Case ID**: `TC_UC08_033`
   - **Repro Rate**: 1/1 lần thực thi (100% - Theo Execution Log).

5. **Bằng chứng còn thiếu để phân tích sâu hơn**:
   - State truyền nguồn gốc truy cập (referrer/source path) của nút Cancel trong router config.

---

### BUG-ACTUAL-010: API backend chấp nhận cập nhật giá trị Status ứng viên trực tiếp qua PUT request

1. **Dòng sự kiện lỗi (Timeline)**:
   - User/Tester thực hiện Test Case `TC_UC08_011`.
   - Gửi request `PUT` trực tiếp qua API (Postman / Script) có chứa trường `status` thay đổi của ứng viên.
   - Kết quả thực tế ghi nhận: API backend xử lý thành công và chấp nhận cập nhật giá trị `status` của ứng viên theo dữ liệu gửi lên từ request mà không thực hiện cơ chế chặn hoặc loại bỏ trường này.

2. **Phân loại lỗi (Bug Classification)**:
   - **Category**: Security / Business Logic Validation Bug.
   - **Layer**: Backend API (Thiếu validation phân quyền / kiểm tra trường chỉ đọc ở tầng Controller/Service).

3. **Đánh giá tác động (Impact Assessment)**:
   - **Mức độ nghiêm trọng (Severity)**: `Major`
   - **Tác động nghiệp vụ**: Vi phạm nghiêm trọng ràng buộc nghiệp vụ BR-02 và BR-03 (Trạng thái ứng viên không được phép chỉnh sửa thủ công mà phải thay đổi tự động theo lịch phỏng vấn/offer). Lỗ hổng API cho phép attacker hoặc user lách luật cập nhật trạng thái hệ thống trái phép.

4. **Truy vết kiểm thử (Traceability)**:
   - **Test Case ID**: `TC_UC08_011`
   - **Repro Rate**: 1/1 lần thực thi (100% - Theo Execution Log).

5. **Bằng chứng còn thiếu để phân tích sâu hơn**:
   - Source code của API Endpoint xử lý `PUT /candidates/{id}` (kiểm tra DTO mapping và logic loại bỏ trường `status`).