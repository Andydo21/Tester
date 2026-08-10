# BÁO CÁO: HUMAN REVIEW 3 — AI SELF-REVIEW VS HUMAN REVIEW COMPARISON

* **Dự án**: IMS Recruitment - UC08
* **Người thực hiện**: Đỗ Đăng An (Group 5)
* **Giai đoạn**: Giai đoạn 1 (Thiết kế Test Case)
* **Tác vụ**: So sánh kết quả AI tự kiểm tra (AI Self-Review) và Con người kiểm tra (Human Review) bộ Test Cases

---

## 1. KẾT QUẢ AI SELF-REVIEW (AI tự soi lỗi ở Node 7)

Trong quá trình chạy workflow, Node 7 (AI Self-Review) đóng vai trò là một reviewer khắt khe đã phát hiện ra các vấn đề sau trong bản phác thảo Test Cases:
* **Vấn đề 1 (Quality)**: Một số trường hợp Kết quả mong đợi (Expected Result) viết chung chung kiểu *"Hệ thống cập nhật thành công"*, chưa đo lường được (chưa ghi rõ là lưu vào database hay hiển thị thông báo gì).
* **Vấn đề 2 (Traceability)**: Thiếu trường **Source** tham chiếu về `COND_UC08_009` ở một số ca kiểm thử giao diện.
* **Vấn đề 3 (Priority)**: Gán Priority `P1` cho một số ca kiểm thử low-risk (như kiểm tra font chữ giao diện).
* **Điểm tự chấm chất lượng bộ Test Case**: **8.5 / 10**

---

## 2. KẾT QUẢ HUMAN REVIEW (Con người tự tìm lỗi và bổ sung)

Sau khi đọc bản báo cáo tự soi của AI và đối chiếu thủ công với Use Case UC08 gốc, tôi (Human Reviewer) đã phát hiện thêm các lỗi quan trọng mà AI bỏ sót:
* **Lỗi bỏ sót 1 (Nghiệp vụ biên)**: AI không thiết kế ca kiểm thử trường hợp người dùng nhập số năm kinh nghiệm là số âm (đây là lỗ hổng kiểm duyệt logic đầu vào).
* **Lỗi bỏ sót 2 (Bảo mật & Luồng chính)**: AI bỏ sót kiểm thử việc trùng lặp Email giữa các ứng viên khác nhau khi cập nhật.
* **Lỗi bỏ sót 3 (Trải nghiệm người dùng)**: Nút **Cancel** từ màn hình chi tiết chuyển hướng sai luồng về trang danh sách ứng viên (không giữ nguyên bộ lọc filter).
* **Lỗi bỏ sót 4 (Giao diện hiển thị)**: Lỗi Breadcrumb hiển thị sai cấp khi truy cập từ danh sách ứng viên.

---

## 3. BẢNG SO SÁNH THỰC NGHIỆM

| Tiêu chí | AI Self-Review (Node 7) | Human Review (Con người) | Nhận xét |
| :--- | :---: | :---: | :--- |
| **Số lỗi phát hiện** | 3 lỗi | 4 lỗi | Con người phát hiện được các lỗi nghiệp vụ sâu hơn. |
| **Loại lỗi tập trung** | Lỗi định dạng, thiếu link, gán sai priority đơn giản. | Lỗi logic nghiệp vụ, lỗi bảo mật dữ liệu, lỗi luồng điều hướng. | AI mạnh về quét lỗi cấu trúc, con người mạnh về tư duy nghiệp vụ. |
| **Mức độ rủi ro của lỗi** | Thấp | Cao (Critical & Major) | Lỗi trùng email và nhập số âm có thể gây ô nhiễm dữ liệu hệ thống. |

---

## 4. KẾT LUẬN & BÀI HỌC KINH NGHIỆM
* **AI Self-Review có thay thế được Human Review không?** 
  * **KHÔNG THỂ**. AI Self-Review rất tốt trong việc phát hiện các lỗi định dạng và cấu trúc văn bản thô, nhưng hoàn toàn bị mù trước các lỗi logic nghiệp vụ sâu và kiểm thử biên phức tạp.
* **Chốt chất lượng bộ Test Case**: Bộ Test Case đã được chỉnh sửa thủ công để bổ sung đầy đủ 4 lỗi bỏ sót, nâng tổng số ca kiểm thử lên **37 Test Cases** hoàn chỉnh và đạt chuẩn chất lượng nộp bài.