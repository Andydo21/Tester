| Cond ID | Mo ta dieu kien | Loai (Pos/Neg) | Trace | Risk Level |
| :--- | :--- | :--- | :--- | :--- |
| TC_BR01_01 | Kiểm tra hệ thống cho phép submit thành công khi điền đầy đủ tất cả các trường bắt buộc (`*`). | Positive | BR-01 / BRL-8-01 | High |
| TC_BR01_02 | Kiểm tra hệ thống hiển thị thông báo lỗi `ME002` ("Required field") khi để trống một hoặc nhiều trường bắt buộc. | Negative | BR-01 / BRL-8-01 | High |
| TC_BR02_01 | Kiểm tra trường Status hiển thị ở chế độ chỉ đọc (Label) và người dùng không thể chỉnh sửa thủ công. | Positive | BR-02 / REF 13 | High |
| TC_BR02_02 | Kiểm tra hệ thống từ chối hoặc không cho phép thao tác thay đổi giá trị trực tiếp trên trường Status khi người dùng cố gắng tương tác. | Negative | BR-02 / REF 13 | High |
| TC_BR03_01 | Kiểm tra hệ thống cập nhật thông tin ứng viên thành công, điều hướng về màn hình danh sách và hiển thị thông báo `ME014` khi click "Submit". | Positive | BR-03 / REF 21 | High |
| TC_BR03_02 | Kiểm tra hệ thống hiển thị thông báo lỗi `ME013` ("Failed to update change") và giữ nguyên màn hình Edit khi quá trình cập nhật dữ liệu thất bại. | Negative | BR-04 / REF 21 | High |
| TC_BR04_01 | Kiểm tra hệ thống ghi nhận thành công lỗi hệ thống/DB giả lập khi submit và chặn không cho điều hướng màn hình. | Positive | BR-04 / Điểm mơ hồ #5 | High |
| TC_BR04_02 | Kiểm tra hệ thống không làm mất dữ liệu đã nhập trên form khi xảy ra lỗi update `ME013`. | Negative | BR-04 / Điểm mơ hồ #5 | High |
| TC_BR05_01 | Kiểm tra hành vi click nút "Cancel" giúp hủy bỏ thay đổi và quay lại đúng màn hình danh sách ứng viên (Basic Flow). | Positive | BR-05 / REF 22 | Low |
| TC_BR05_02 | Kiểm tra hành vi click nút "Cancel" giúp hủy bỏ thay đổi và quay lại đúng màn hình chi tiết ứng viên (Alternative Flow). | Positive | BR-05 / REF 22 | Low |
| TC_BR06_01 | Kiểm tra Breadcrumb hiển thị "Candidate list" khi truy cập màn hình edit từ danh sách ứng viên. | Positive | BR-06 / REF 2 | Low |
| TC_BR06_02 | Kiểm tra Breadcrumb hiển thị "View Candidate information" khi truy cập màn hình edit từ màn hình chi tiết. | Positive | BR-06 / REF 2 | Low |
| TC_BR07_01 | Kiểm tra nút "Assign me" tự động điền tên tài khoản đang đăng nhập vào trường Recruiter khi click. | Positive | BR-07 / REF 19 | Medium |
| TC_BR07_02 | Kiểm tra hệ thống cho phép Recruiter chỉnh sửa thủ công giá trị trường Recruiter sau khi đã dùng tính năng "Assign me". | Positive | BR-07 / REF 19 | Medium |
| TC_BR08_01 | Kiểm tra hệ thống chấp nhận định dạng dữ liệu hợp lệ cho các trường Email, Phone number và D.O.B. | Positive | BR-08 / REF 6, 8, 10 | Medium |
| TC_BR08_02 | Kiểm tra hệ thống hiển thị lỗi định dạng khi người dùng nhập sai cấu trúc email, ký tự không hợp lệ vào số điện thoại hoặc sai định dạng ngày tháng. | Negative | BR-08 / REF 6, 8, 10 | Medium |