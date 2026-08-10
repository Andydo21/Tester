# BÁO CÁO: HUMAN FINAL REVIEW (ĐÁNH GIÁ CHẤT LƯỢNG & ĐO LƯỜNG AI) - UC08

* **Dự án**: IMS Recruitment - Mock Project UC08
* **Người thực hiện**: Đỗ Đăng An (Group 5)
* **Use Case**: UC08 - Edit Candidate Information (Chỉnh sửa thông tin Ứng viên)
* **Vai trò**: QA Lead / Human Reviewer

Báo cáo này đo lường hiệu quả thời gian và chất lượng khi ứng dụng AI (Generative AI) vào từng bước của quy trình thiết kế kiểm thử, phân tích lỗi và tạo báo cáo cho Use Case UC08.

---

## 1. BẢNG ĐO LƯỜNG THỜI GIAN & CHẤT LƯỢNG SỬ DỤNG AI

Dưới đây là số liệu thực tế ghi nhận sau khi thực hiện đầy đủ các bước trong quy trình:

| Bước | Nội dung công việc | Thời gian AI (AI time) | Thời gian Human review | Ước lượng thủ công (Manual estimate) | Số lỗi ảo tưởng (Hallucination count) | % học viên phải sửa | Tổng số Output (Total artifacts) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **GD1** | Requirement Review (Làm rõ mập mờ) | 5 phút | 10 phút | 30 phút | 0 | 5% | 1 báo cáo |
| **GD1** | Risk Analysis (Phân tích rủi ro) | 8 phút | 10 phút | 45 phút | 1 | 10% | 8 rủi ro |
| **GD1** | Test Conditions (Điều kiện kiểm thử) | 8 phút | 10 phút | 45 phút | 1 | 10% | 12 điều kiện |
| **GD1** | Test Cases (Thiết kế 37 Test cases) | 12 phút | 15 phút | 150 phút | 2 | 15% | 37 test cases |
| **GD1** | AI Self-Review (AI tự đánh giá) | 2 phút | 2 phút | 15 phút | 0 | 5% | 1 tài liệu |
| **GD3** | Bug Analysis & RCA (Phân tích lỗi) | 10 phút | 10 phút | 60 phút | 0 | 5% | 5 giả thuyết |
| **GD3** | Bug Report & Jira Ticket (Tạo ticket) | 5 phút | 10 phút | 60 phút | 0 | 5% | 10 tài liệu |
| **GD4** | Test Summary Report (Báo cáo chất lượng) | 3 phút | 5 phút | 45 phút | 0 | 0% | 1 báo cáo |
| **GD4** | Human Final Review & Decision (GO/NO-GO) | 2 phút | 5 phút | 15 phút | 0 | 0% | 1 quyết định |
| **-** | **TỔNG CỘNG** | **55 phút (A)** | **77 phút (H)** | **470 phút (M = ~7.8 giờ)** | **4 lỗi (X)** | **T.Bình: 6.1%** | **TỔNG (T) = 76** |

---

## 2. GIẢI THÍCH Ý NGHĨA CÁC THAM SỐ ĐO LƯỜNG

1. **Thời gian AI (AI time)**: Thời gian thực tế tương tác với AI (gửi prompt và nhận kết quả, bao gồm cả tối ưu hóa câu lệnh).
2. **Thời gian Human review**: Thời gian con người đọc hiểu, đối chiếu tài liệu Use Case gốc, chỉnh sửa lỗi sai của AI, và viết tài liệu nhận xét.
3. **Ước lượng thủ công (Manual estimate)**: Thời gian ước tính nếu một tester có kinh nghiệm tự làm hoàn toàn từ đầu bằng phương pháp thủ công không dùng AI.
4. **Số lỗi ảo tưởng (Hallucination count)**: Số lượng chi tiết do AI tự ý bịa ra mà không có cơ sở trong tài liệu đặc tả gốc.
5. **% học viên phải sửa**: Tỷ lệ khối lượng công việc trong output của AI mà con người bắt buộc phải thay đổi hoặc viết lại để đảm bảo độ chính xác.

---

## 3. CÁC CHỈ SỐ ĐÁNH GIÁ HIỆU NĂNG (Evaluation Metrics)

1. **Metric 1: ROI (Return on Investment) lý thuyết**:
   - $\text{ROI} = \frac{\text{Manual} - \text{AI}}{\text{Manual}} \times 100\% = \frac{470 - 55}{470} \times 100\% \approx 88.3\%$
2. **Metric 2: Effective Time Saved (Thời gian tiết kiệm thực tế)**:
   - $\text{Effective saved} = \text{Manual} - (\text{AI} + \text{Human Review}) = 470 - (55 + 77) = 338 \text{ phút} \approx 5.6 \text{ giờ}$
3. **Metric 3: Effective ROI (ROI thực tế)**:
   - $\text{Effective ROI} = \frac{\text{Effective saved}}{\text{Manual}} \times 100\% = \frac{338}{470} \times 100\% \approx 71.9\%$
4. **Metric 4: Hallucination Rate (Tỉ lệ lỗi ảo tưởng)**:
   - $\text{Hallucination rate} = \frac{\text{Số lỗi ảo tưởng}}{\text{Tổng sản phẩm}} \times 100\% = \frac{4}{76} \times 100\% \approx 5.26\%$

---

## 4. KẾT LUẬN & KHUYẾN NGHỊ
- **Effective ROI đạt ~72%**: Cho thấy việc kết hợp AI giúp tăng năng suất vượt trội, tiết kiệm được **5.6 giờ làm việc** cho 1 Use Case.
- **Tỷ lệ ảo tưởng thấp (5.26%)**: Có được nhờ việc áp dụng chặt chẽ các template và quy tắc nghiệp vụ rõ ràng ở Giai đoạn 3 & 4.
- **Khuyến nghị**: Bắt buộc phải duy trì quy trình kiểm duyệt **Human-in-the-loop** vì AI vẫn bịa khoảng 5% thông tin ở khâu thiết kế test case (GD1).
