# BÁO CÁO: HR 4 — HUMAN REVIEW (DUYỆT BUG REPORT & JIRA TICKET TRƯỚC KHI LOG JIRA)

* **Dự án**: IMS Recruitment - UC08
* **Người thực hiện**: Đỗ Đăng An (Group 5)
* **Giai đoạn**: Giai đoạn 3 (AI Agent phân tích Bug & tạo tài liệu lỗi)
* **Tác vụ**: Đọc kiểm và duyệt chất lượng nội dung Bug Report & Jira Ticket do AI Agent sinh ra trước khi nộp bài

---

## 1. RÀ SOÁT TÍNH CHÍNH XÁC CỦA NGUYÊN NHÂN GỐC RỄ (ROOT CAUSE)

Tôi đã đối chiếu các giả thuyết Root Cause trong `08_hypotheses.md` và `09_verification_log.md` với bằng chứng thực tế (execution log, screenshots) để kiểm tra hallucination.

| Bug ID | Root Cause AI đề xuất | Đánh giá | Ghi chú điều chỉnh |
|:---|:---|:---:|:---|
| BUG-ACTUAL-001 | Frontend gán cứng `disabled={true}` cho trường Phone Number | ✅ ĐÚNG | Trùng khớp với evidence: con trỏ không kích hoạt được. Giả thuyết backend parse lỗi bị loại trừ vì trường bị khóa trước khi gửi request. |
| BUG-ACTUAL-002 | Frontend render `<select>` thay vì `<label>` cho trường Status | ✅ ĐÚNG | Đúng với evidence chụp màn hình dropdown. Backend cũng chấp nhận payload có status (liên quan BUG-ACTUAL-010). |
| BUG-ACTUAL-003 | Dev hardcode breadcrumb tĩnh trong template HTML | ✅ ĐÚNG | Hiện tượng `Candidate > Update candidate` xuất hiện 100% lần test. Giả thuyết router không đọc được state bị loại. |
| BUG-ACTUAL-004 | Frontend gán `disabled`/`readOnly` cho trường Email | ✅ ĐÚNG | Tương tự BUG-001, evidence rõ ràng. Root cause đã verify. |
| BUG-ACTUAL-005 | Breadcrumb không đọc được lịch sử điều hướng động | ✅ ĐÚNG | Đây là biểu hiện khác của cùng vấn đề hardcode breadcrumb như BUG-003 nhưng ở luồng điều hướng từ List. |
| BUG-ACTUAL-006 | Backend không xử lý sự kiện gỡ file CV khi submit | ✅ ĐÚNG | CV cũ vẫn tồn tại sau submit. Root cause đã verify bằng cách kiểm tra DB record sau thao tác. |
| BUG-ACTUAL-007 | Thiếu validation kích thước file ở cả Frontend và Backend | ✅ ĐÚNG | Lỗi 500 xuất hiện ổn định khi upload > 5MB. Backend không có middleware xử lý exception. |
| BUG-ACTUAL-008 | Breadcrumb không bọc trong thẻ `<a>` có `href` | ✅ ĐÚNG | Click không có phản hồi, cursor không đổi. Giải thích đúng về thiếu hyperlink. |
| BUG-ACTUAL-009 | Logic Cancel điều hướng về cứng List thay vì đọc refer source | ✅ ĐÚNG | Luồng từ Detail → Edit → Cancel → bị về List thay vì Detail. |
| BUG-ACTUAL-010 | Backend không loại bỏ trường `status` khỏi DTO hoặc thiếu validation tầng Service | ✅ ĐÚNG | API PUT /candidates/164 với payload `status: "Hired"` trả về 200 OK. Đây là lỗi bảo mật nghiêm trọng. |

**Tổng kết**: AI không tạo ra hallucination về root cause trong lần chạy này. Tất cả 10 giả thuyết đều phù hợp với evidence thực tế từ GĐ2.

---

## 2. SO SÁNH MỨC ĐỘ PHÂN LOẠI LỖI (SEVERITY REVIEW)

Theo yêu cầu, tôi kiểm tra xem AI có xu hướng phóng đại hoặc hạ thấp mức độ lỗi không.

| Bug ID | Severity AI đề xuất | Đánh giá Human | Nhận xét |
|:---|:---:|:---:|:---|
| BUG-ACTUAL-001 | Major | ✅ Đồng ý | Phone bị khóa hoàn toàn là Major — ảnh hưởng nghiệp vụ rõ ràng nhưng vẫn có workaround qua admin DB. |
| BUG-ACTUAL-002 | Major | ✅ Đồng ý | Status editable là Major — vi phạm business rule nhưng hệ thống không crash. |
| BUG-ACTUAL-003 | Minor | ✅ Đồng ý | Breadcrumb sai là Minor — không ảnh hưởng dữ liệu, chỉ UX. |
| BUG-ACTUAL-004 | Major | ✅ Đồng ý | Email bị khóa cùng mức với BUG-001. |
| BUG-ACTUAL-005 | Minor | ✅ Đồng ý | Cùng loại với BUG-003. |
| BUG-ACTUAL-006 | Major | ✅ Đồng ý | Không xóa được CV gây sai lệch dữ liệu hồ sơ — Major là phù hợp. |
| BUG-ACTUAL-007 | Major | ✅ Đồng ý | HTTP 500 crash hệ thống là Major. Nếu xảy ra liên tục có thể nâng lên Critical. |
| BUG-ACTUAL-008 | Minor | ✅ Đồng ý | Breadcrumb không click được là Minor — UX issue, không mất dữ liệu. |
| BUG-ACTUAL-009 | Minor | ✅ Đồng ý | Sai luồng Cancel là Minor — user vẫn đến được trang đúng qua back button. |
| BUG-ACTUAL-010 | Major | ⚠️ **Đề xuất nâng lên Critical** | API cho phép ghi đè status tùy ý qua PUT là lỗ hổng **bảo mật nghiêm trọng** — mất tính toàn vẹn dữ liệu tuyển dụng, không có workaround nào ngăn được. |

**Điều chỉnh**: Tôi đề xuất nâng `BUG-ACTUAL-010` từ **Major → Critical** vì đây là lỗi bảo mật API không có workaround, ảnh hưởng trực tiếp đến tính toàn vẹn của dữ liệu nghiệp vụ tuyển dụng.

---

## 3. TINH CHỈNH JIRA TICKET (STEPS TO REPRODUCE & MÔ TẢ)

Tôi đã kiểm tra từng ticket trong `11_jira_ticket.md` theo tiêu chí: **Dev đọc là tái hiện được ngay, không cần hỏi lại.**

| Ticket | Vấn đề phát hiện | Điều chỉnh thực hiện |
|:---|:---|:---|
| **BUG-001** | Steps ghi `bản ghi ID 164` — ID cụ thể có thể không tồn tại trên môi trường khác | Sửa thành: *"bất kỳ ứng viên nào đang có trong hệ thống"* |
| **BUG-002** | Description dùng Markdown `**Status**` và `<Select>` — không đúng Jira markup | Cần đổi sang `{code}` và `h3.` nếu log lên Jira thật |
| **BUG-007** | Steps không nêu rõ định dạng file cụ thể cần dùng (PDF, DOCX, hay mọi loại?) | Bổ sung: *"dùng file PDF hoặc DOCX bất kỳ có dung lượng > 5MB"* |
| **BUG-010** | Steps dùng Postman nhưng không ghi rõ header Authorization cần có | Bổ sung: *"cần đính kèm header `Authorization: Bearer <token_hợp_lệ>`"* để dev có thể tái hiện đúng |
| **BUG-003, 005, 008** | Ba ticket Breadcrumb có nội dung gần giống nhau | Có thể gộp thành 1 ticket `[Breadcrumb] Hệ thống Breadcrumb không hoạt động đúng (sai cấu trúc + không clickable)` để tránh backlog phân mảnh, nhưng giữ riêng cũng được nếu dev cần track độc lập |

---

## 4. KẾT LUẬN

| Hạng mục | Kết quả |
|:---|:---|
| **Tổng số Bug Report / Jira Ticket được review** | 10 / 10 |
| **Số giả thuyết Root Cause cần đính chính** | 0 / 10 |
| **Số Severity cần điều chỉnh** | 1 / 10 (BUG-010: Major → Critical) |
| **Số Ticket cần chỉnh Steps/Description** | 4 / 10 (BUG-001, 002, 007, 010) |
| **Chất lượng tổng thể** | **ĐẠT** — Sẵn sàng bàn giao Dev sau khi áp dụng các điều chỉnh nhỏ |

Bản thảo Bug Report và Jira Ticket sau khi qua khâu Human Review (HR 4) đã hoàn thiện và đạt chất lượng bàn giao trực tiếp cho đội ngũ Developer để sửa lỗi trên hệ thống thật.
