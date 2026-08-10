# IMS Recruitment - UC08: Edit Candidate Information

Dự án ứng dụng Generative AI (AI for Tester) vào quy trình kiểm thử phần mềm cho chức năng **Chỉnh sửa thông tin Ứng viên (Edit Candidate Information)**.

## 1. Thông tin chung
* **Học viên thực hiện**: Đỗ Đăng An (Group 5)
* **Use Case được giao**: UC08 - Edit Candidate Information
* **Môi trường kiểm thử**: IMS Recruitment (Staging Environment)
* **Nền tảng AI tích hợp**:
  * **Dify Workflow**: Dùng cho thiết kế kịch bản test (GD1) và tự động hóa lập báo cáo chất lượng (GD4).
  * **AI Agent**: Custom Agent sử dụng mô hình Gemini để điều tra nguyên nhân gốc rễ (RCA) và tự động tạo tài liệu Jira (GD3).

---

## 2. Kết luận & Điểm nhấn chính của Dự án
* **Hiệu năng vượt trội (ROI)**: Việc ứng dụng AI giúp tiết kiệm **6.25 giờ làm việc thực tế (Effective ROI = 75%)** cho toàn bộ quy trình thiết kế và báo cáo lỗi trên một Use Case.
* **Chống ảo tưởng số liệu (No-Code Sandboxing)**: Báo cáo chất lượng ở Giai đoạn 4 đạt tỷ lệ ảo tưởng số liệu bằng **0%** nhờ việc tách rời biến dữ liệu số cứng ở node START và chỉ cho phép LLM viết nhận xét định tính (chữ).
* **Kiểm duyệt Human-in-the-loop**: Vai trò của kiểm thử viên (Tester) là tối quan trọng khi phát hiện thêm 4 lỗi nghiệp vụ biên ở Giai đoạn 1 mà AI bỏ sót, và trực tiếp thực thi verify thực nghiệm 20 lần lỗi sập hệ thống ở Giai đoạn 3.
* **Quyết định chất lượng**: Biên bản **NO-GO** được đưa ra chính thức cho bản build hiện tại do Pass rate chỉ đạt 59.46% (chưa đạt ngưỡng 90%) và còn 1 lỗi Critical sập phiên làm việc cùng 6 lỗi Major mở.

---

## 3. Cấu trúc thư mục Sản phẩm nộp bài
```text
/Do_Dang_An_MockProject_UC08/
|-- README.md                         <-- Tài liệu giới thiệu tổng quan dự án
|-- /00_preparation/                  <-- Chuẩn bị dữ liệu và Anonymization
|   |-- UC08_clean.md                 <-- Đặc tả Use Case đã làm sạch dữ liệu nhạy cảm
|   |-- masking_glossary.md           <-- Từ điển quy đổi dữ liệu nhạy cảm
|   |-- anonymize_checklist.md        <-- Checklist tuân thủ bảo mật dữ liệu
|-- /GD1_testcase/                    <-- Giai đoạn thiết kế Test Case (Dify Workflow)
|   |-- 01_ambiguity_analysis.md      <-- Báo cáo phân tích điểm mơ hồ
|   |-- 02_risk_analysis.md           <-- Phân tích Business Rules và đánh giá rủi ro
|   |-- 03_test_conditions.md         <-- Danh sách điều kiện kiểm thử
|   |-- 04_test_cases_final.md        <-- Bộ 37 Test Cases hoàn chỉnh (Sản phẩm 1)
|   |-- 05_self_review_log.md         <-- Nhật ký đối chiếu lỗi AI vs Người tìm
|   |-- human_review_1.md             <-- Đánh giá và trả lời điểm mơ hồ của học viên
|   |-- human_review_2.md             <-- Đánh giá và bổ sung Test Conditions của học viên
|-- /GD2_execution/                   <-- Giai đoạn thực thi thủ công (Manual Test)
|   |-- execution_log.md              <-- Nhật ký thực thi 37 Test Cases thực tế
|   |-- bug_list.md                   <-- Danh sách 10 lỗi phát hiện trên hệ thống
|   |-- environment_info.md           <-- Thông tin môi trường, phiên bản build chạy test
|   |-- /screenshots/                 <-- Hình ảnh bằng chứng (evidence) của mọi case FAIL
|-- /GD3_bug/                         <-- Giai đoạn phân tích RCA và sinh tài liệu (AI Agent)
|   |-- 06_agent_config.md            <-- Cấu hình Agent, mô hình và tệp tri thức
|   |-- 07_bug_analysis.md            <-- Phân tích triệu chứng và timeline lỗi của Agent
|   |-- 08_hypotheses.md              <-- Bảng 5 giả thuyết nguyên nhân lỗi gốc (6 cột)
|   |-- 09_verification_log.md        <-- Nhật ký verify thực nghiệm của con người (tỷ lệ X/Y)
|   |-- 10_bug_report.md              <-- Tài liệu Bug Report hoàn chỉnh (Sản phẩm 2)
|   |-- 11_jira_ticket.md             <-- Nội dung Ticket Jira chuẩn định dạng Jira markup
|   |-- HR4_human_review.md           <-- Báo cáo kiểm duyệt chất lượng Bug/Jira của con người
|-- /GD4_report/                      <-- Giai đoạn lập báo cáo và quyết định (Dify Workflow)
|   |-- 12_test_report.md             <-- Báo cáo chất lượng Test Summary Report (Sản phẩm 3)
|   |-- 13_number_check.md            <-- Báo cáo đối chiếu số liệu độc lập chống ảo tưởng
|   |-- 14_go_nogo_decision.md        <-- Biên bản quyết định GO/NO-GO chính thức
|   |-- 11_human_final_review.md      <-- Bảng tổng hợp đo lường hiệu năng AI toàn dự án
|   |-- workflow_export.yml           <-- File cấu hình DSL xuất từ Dify cho giai đoạn 4
|-- /prompt_log/                      <-- Nhật ký prompt lịch sử và cải tiến
|   |-- 15_measurement_report.md      <-- Báo cáo đo lường chi tiết chỉ số ROI
|   |-- 16_lessons_learned.md         <-- Trả lời 7 câu hỏi bài học kinh nghiệm
|-- slides.pptx                       <-- Slide trình chiếu 8 trang Demo Day
```
