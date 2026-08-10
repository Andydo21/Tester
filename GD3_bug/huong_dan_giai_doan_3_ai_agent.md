# HƯỚNG DẪN SỬ DỤNG AI AGENT ĐỂ PHÂN TÍCH BUG VÀ PHÁT HÀNH JIRA TICKET (GIAI ĐOẠN 3)

> **Mục tiêu:** Sử dụng tác nhân AI (AI Agent) để tự động phân tích hành vi lỗi, xác định nguyên nhân gốc rễ (Root Cause), lập báo cáo lỗi chuẩn hóa và chuẩn bị Jira Tickets để sẵn sàng log lên hệ thống quản lý.
> **Sản phẩm đầu ra:** Các tệp phân tích và rà soát lỗi trong thư mục `ai_for_UC-part3/`.

---

## 1. CÁC TỆP SẢN PHẨM BẮT BUỘC

Học viên phải hoàn thành và đặt các tệp sau vào thư mục `ai_for_UC-part3/`:

1. **`06_agent_config.md`**: Cấu hình chi tiết của AI Agent (System Prompt, các thông số nhiệt độ Temperature, Max Tokens, Mô hình sử dụng...).
2. **`07_bug_analysis.md`**: Báo cáo phân tích hành vi lỗi từ AI Agent dựa trên logs và ảnh chụp màn hình.
3. **`08_hypotheses.md`**: Các giả thuyết về nguyên nhân gốc rễ (Root Cause Hypotheses) được đề xuất bởi AI và rà soát bởi người.
4. **`09_verification_log.md`**: Nhật ký xác minh (Database query, code inspection, logs check) để chứng minh giả thuyết đúng hay sai.
5. **`10_bug_report.md`**: Báo cáo lỗi hoàn chỉnh đã được cấu trúc hóa theo chuẩn.
6. **`11_jira_ticket.md`**: Danh sách các ticket Jira đã được tạo sẵn tiêu đề, mô tả chi tiết, phân nhóm dự án để sẵn sàng log.
7. **`HR4_human_review.md`**: Báo cáo Human Review giai đoạn 3 (Đọc và đối soát các thông tin lỗi do AI phân tích, điều chỉnh mức độ nghiêm trọng và chỉnh sửa thông tin mô tả ticket Jira trước khi submit).

---

## 2. HƯỚNG DẪN CẤU HÌNH AI AGENT (NODE 3 & AGENT)

* **Thiết lập System Prompt:** Agent phải đóng vai trò là một Senior QA/Software Engineer để thực hiện phân tích tĩnh (static analysis) kết hợp phân tích động qua log/screnshots.
* **Quy trình phân tích:**
  1. Input: Cung cấp bug description sơ bộ + error log + screenshot.
  2. Phân tích: Đưa ra 2-3 giả thuyết nguyên nhân gốc rễ khả thi nhất.
  3. Lập phương án kiểm chứng: Đề xuất cách kiểm chứng giả thuyết (ví dụ: câu lệnh SQL select cần chạy để xem data, hoặc chỗ cần soi trong source code).
  4. Lập Jira Ticket: Đóng gói thông tin thành định dạng Jira chuẩn (Summary, Description, Steps to Reproduce, Expected vs Actual, Environment, Priority, Severity).

---

## 3. QUY TRÌNH HUMAN REVIEW (HUMAN REVIEW 4)

Học viên phải tạo tệp `HR4_human_review.md` để ghi nhận các điểm sau:
- [ ] Rà soát tính chính xác của nguyên nhân gốc rễ do AI đề xuất. Đánh dấu các giả thuyết sai hoặc bị "ảo tưởng" (hallucination) bởi AI.
- [ ] So sánh mức độ phân loại lỗi: AI đánh giá Severity của lỗi có phù hợp với thực tế vận hành và mức độ ảnh hưởng kinh doanh của khách hàng hay không (Ví dụ: AI có xu hướng phóng đại lỗi nhỏ thành Critical, hoặc hạ thấp lỗi bảo mật dữ liệu).
- [ ] Tinh chỉnh thông tin mô tả các bước tái hiện lỗi trong Jira Ticket để đảm bảo lập trình viên đọc là hiểu ngay và chạy được.
