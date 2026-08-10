# ANONYMIZE CHECKLIST — KIỂM TRA TUÂN THỦ BẢO MẬT DỮ LIỆU (UC08)

Tài liệu rà soát đảm bảo không có bất kỳ thông tin nhạy cảm thực tế (PII - Personally Identifiable Information hoặc System Metadata) nào bị lọt vào các prompt gửi lên các mô hình Generative AI công cộng.

| # | Hạng mục kiểm tra bảo mật | Trạng thái (ĐẠT / LỖI) | Biện pháp xử lý |
| :---: | :--- | :---: | :--- |
| **1** | Loại bỏ tên thật của các nhân viên, ứng viên, hoặc người dùng thực tế khỏi Use Case và logs. | **ĐẠT** | Toàn bộ được thay thế bằng tên đại diện hoặc placeholder dạng `Candidate Name`, `recruiter_user_01`. |
| **2** | Loại bỏ địa chỉ email thực tế của ứng viên/nhân viên. | **ĐẠT** | Tất cả email chuyển thành tên miền ảo `@example.com`. |
| **3** | Loại bỏ số điện thoại cá nhân thực tế. | **ĐẠT** | Thay thế bằng các chuỗi kiểm thử đại diện hoặc chuỗi nhập liệu mô phỏng. |
| **4** | Che giấu URL hệ thống nội bộ của doanh nghiệp. | **ĐẠT** | Chuyển đổi URL sang dạng `https://system.example.com/edit-candidate`. |
| **5** | Loại bỏ các mã bí mật, tokens, API keys hoặc mật khẩu trong log HTTP. | **ĐẠT** | Che giấu hoặc xóa hoàn toàn các chuỗi nhạy cảm trong HTTP Headers/Cookies. |
| **6** | Rà soát các tài liệu đính kèm (CV) kiểm thử. | **ĐẠT** | CV mẫu sử dụng tệp ảo không chứa thông tin lý lịch cá nhân thật. |

---
**Xác nhận tuân thủ**: Học viên Đỗ Đăng An đã hoàn thành việc rà soát và đảm bảo 100% dữ liệu dùng trong dự án đã được làm sạch trước khi gửi lên mô hình ngôn ngữ lớn (LLM).
