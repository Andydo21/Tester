# MASKING GLOSSARY — TỪ ĐIỂN QUY ĐỔI THÔNG TIN NHẠY CẢM (UC08)

Tài liệu này ghi nhận ánh xạ giữa các thông tin bảo mật, nhạy cảm của hệ thống IMS Recruitment thực tế với các thông tin đã được ẩn danh (masked) trong tài liệu đặc tả kiểm thử của dự án UC08.

| Loại dữ liệu | Dữ liệu gốc bảo mật (IMS Production) | Dữ liệu ẩn danh thay thế (Masked Data) |
| :--- | :--- | :--- |
| **Hệ thống / URL** | `https://ims-recruitment.fsoft.fpt.vn` | `https://system.example.com` |
| **Tên Ứng viên** | Nguyễn Văn A, Lê Thị B... | `Candidate Name`, `candidate_user` |
| **Email Ứng viên** | `nguyenvana@gmail.com` | `candidate.email@example.com` |
| **Số điện thoại** | `0912345678`, `0988776655` | `Type a number...` (Placeholder) |
| **Tài khoản Recruiter** | `an.dodang@fpt.edu.vn` (andd12) | `recruiter_user_01` |
| **Tên tệp đính kèm** | `CV_NguyenVanA_JavaDev.pdf` | `CV-Candidate-File.pdf` |
| **Địa chỉ ứng viên** | `8A Tôn Thất Thuyết, Mỹ Đình, Hà Nội` | `Type an address...` |
| **Tên Người dùng** | `admin_cpl_2026` | `user_hr` |
