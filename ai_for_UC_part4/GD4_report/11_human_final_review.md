# BÁO CÁO: HUMAN FINAL REVIEW (ĐÁNH GIÁ HIỆU QUẢ SỬ DỤNG AI) - UC08

* **Dự án**: IMS Recruitment - Mock Project UC08
* **Người thực hiện**: Đỗ Đăng An (Group 5)
* **Use Case**: UC08 - Edit Candidate Information (Chỉnh sửa thông tin Ứng viên)
* **Vai trò**: QA Lead / Human Reviewer

---

## 1. BẢNG THU THẬP SỐ LIỆU ĐO LƯỜNG HIỆU QUẢ AI

Dưới đây là bảng số liệu thu thập thực tế ghi nhận qua các giai đoạn làm việc (định dạng khớp 100% với yêu cầu Slide 17):

| Bước | AI time (phút) | Human review (phút) | Manual est. (phút) | Item AI sinh | Item phải sửa | Số lần AI BỊA |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **GĐ1 - Tìm điểm mơ hồ** | 5 | 10 | 30 | 1 | 0 | 0 |
| **GĐ1 - Risk analysis** | 8 | 10 | 45 | 8 | 1 | 1 |
| **GĐ1 - Test conditions** | 8 | 10 | 45 | 12 | 1 | 1 |
| **GĐ1 - Test cases** | 12 | 15 | 150 | 37 | 3 | 2 |
| **GĐ2 - Phân tích bug** | 10 | 10 | 60 | 5 | 0 | 0 |
| **GĐ2 - Hypotheses** | 5 | 5 | 30 | 10 | 0 | 0 |
| **GĐ2 - Bug report + Jira** | 5 | 10 | 60 | 10 | 1 | 0 |
| **GĐ3 - Test report** | 3 | 5 | 45 | 1 | 0 | 0 |
| **TỔNG** | **56** | **75** | **465** | **84** | **6** | **4** |

*(Ghi chú: Để đồng bộ với các slide bài giảng, các bước Phân tích bug & Jira được quy về GĐ2, và báo cáo Test report được quy về GĐ3).*

---

## 2. BA CHỈ SỐ BẮT BUỘC ĐÁNH GIÁ HIỆU QUẢ AI

Áp dụng chính xác 3 công thức tính toán từ Slide 16:

### Chỉ số 1: Effective Time Saved (Thời gian tiết kiệm THỰC TẾ)
* **Công thức**: 
  $$\text{Effective Time Saved} = \text{Manual est.} - (\text{AI time} + \text{Human review})$$
* **Tính toán**: 
  $$\text{Effective Time Saved} = 465 - (56 + 75) = 334 \text{ phút} \ (\approx 5.57 \text{ giờ})$$
* **Ý nghĩa**: Thời gian thực tế tiết kiệm được sau khi đã trừ đi thời gian vận hành AI và thời gian con người phải ngồi kiểm tra (review) lại.

### Chỉ số 2: Effective ROI (Tỷ lệ tiết kiệm thực tế)
* **Công thức**: 
  $$\text{Effective ROI} = \frac{\text{Effective Time Saved}}{\text{Manual est.}} \times 100\%$$
* **Tính toán**: 
  $$\text{Effective ROI} = \frac{334}{465} \times 100\% \approx 71.83\%$$
* **Ý nghĩa**: Tỷ lệ hiệu quả làm việc tăng thêm khi có sự trợ giúp của AI.

### Chỉ số 3: Hallucination Rate (Tỷ lệ AI bịa thông tin)
* **Công thức**: 
  $$\text{Hallucination Rate} = \frac{\text{Số lần AI bịa}}{\text{Tổng item AI sinh}} \times 100\%$$
* **Tính toán**: 
  $$\text{Hallucination Rate} = \frac{4}{84} \times 100\% \approx 4.76\%$$
* **Ý nghĩa**: Đo lường mức độ "ảo tưởng", tự bịa thông tin sai lệch của mô hình ngôn ngữ lớn (LLM).

---

## 3. KẾT LUẬN & ĐỀ XUẤT HỌC TẬP
- **Tiết kiệm thời gian vượt trội**: AI giúp giải phóng được hơn 5.5 tiếng làm việc thủ công (ROI thực tế đạt gần **72%**). Các tác vụ thiết kế test case và phân tích bug được hưởng lợi nhiều nhất từ AI.
- **Chi phí Human Review là thực tế**: Với tỷ lệ lỗi ảo tưởng khoảng **4.76%**, con người bắt buộc phải có mặt trong quy trình (**Human-in-the-loop**) để rà soát và sửa đổi các thông tin AI bịa trước khi log lên các hệ thống quản lý chính thức như Jira.
