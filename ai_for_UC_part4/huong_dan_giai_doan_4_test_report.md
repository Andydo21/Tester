# HƯỚNG DẪN LẬP BÁO CÁO TỔNG HỢP VÀ ĐÁNH GIÁ CHẤT LƯỢNG (GIAI ĐOẠN 4 - TEST REPORT)

> **Mục tiêu:** Hoàn thiện báo cáo tổng hợp kết quả kiểm thử toàn dự án, đối soát số liệu số lượng (Number Check) để đảm bảo không sai lệch dữ liệu và ra quyết định GO/NO-GO phát hành sản phẩm.
> **Sản phẩm đầu ra:** Các tệp báo cáo tổng hợp trong thư mục `ai_for_UC_part4/GD4_report/` và `ai_for_UC_part4/prompt_log/`.

---

## 1. CÁC TỆP SẢN PHẨM BẮT BUỘC

Học viên phải hoàn thành và đặt các tệp sau vào đúng vị trí:

### Thư mục `ai_for_UC_part4/GD4_report/`
1. **`11_human_final_review.md`**: Báo cáo đánh giá hiệu năng tổng hợp (ROI lý thuyết, ROI thực tế, tỷ lệ lỗi ảo tưởng của AI).
2. **`12_test_report.md`**: Báo cáo kiểm thử cuối kỳ (Test Report) tổng hợp số lượng, tỷ lệ Pass/Fail, phân rã độ nghiêm trọng của bug và kết luận chất lượng.
3. **`13_number_check.md`**: Bảng đối soát số liệu chéo (Number Check) đảm bảo không có bất kỳ sai lệch số lượng nào giữa Test Case, Log chạy máy, Bug List và Test Report.
4. **`14_go_nogo_decision.md`**: Biên bản đánh giá tiêu chí phát hành và ra quyết định phát hành (GO/NO-GO).
5. **`workflow_export.yml`**: Tệp xuất cấu hình Dify Workflow của Giai đoạn 4.

### Thư mục `ai_for_UC_part4/prompt_log/`
1. **`15_measurement_report.md`**: Báo cáo đo lường lượng Token sử dụng, thời gian phản hồi, chi phí ước tính.
2. **`16_lessons_learned.md`**: Báo cáo tổng kết kinh nghiệm và bài học rút ra khi tích hợp AI vào quy trình Test.

---

## 2. QUY TẮC ĐỐI SOÁT SỐ LIỆU (NUMBER CHECK)

Một lỗi rất phổ biến khi viết báo cáo là sai lệch số liệu định lượng (ví dụ: Test Case ghi 37 case Fail, nhưng Bug List chỉ liệt kê 10 bug). Học viên phải tuân thủ nghiêm ngặt quy tắc đối soát chéo:
* **Tổng số Test Cases** = `Pass + Fail + Blocked + Skip` (phải nhất quán giữa Giai đoạn 1 và Giai đoạn 2).
* **Số lượng Test Case FAIL** = `Số lượng BUG trong danh sách` (trừ trường hợp 1 test case phát hiện nhiều bug hoặc ngược lại, tuy nhiên phải giải trình cực kỳ chi tiết trong `13_number_check.md`).
* **Mức độ nghiêm trọng của lỗi (Severity):** Phải đồng bộ giữa `bug_list.md` ở Giai đoạn 2 và `12_test_report.md` ở Giai đoạn 4.

---

## 3. CÁC TIÊU CHÍ GO/NO-GO QUYẾT ĐỊNH PHÁT HÀNH
Học viên phải lập luận thuyết phục dựa trên các chỉ số định lượng:
* **Tiêu chí GO (Phát hành):**
  * Pass rate đạt yêu cầu tối thiểu (thường là > 90% hoặc 95% tùy dự án).
  * Không còn tồn đọng lỗi Critical và High.
  * Các lỗi Medium/Low còn lại có phương án khắc phục tạm thời (workaround) và được BA/PO chấp thuận.
* **Tiêu chí NO-GO (Hoãn phát hành):**
  * Tồn đọng ít nhất 1 lỗi Critical hoặc High chưa giải quyết.
  * Pass rate quá thấp dưới mức cho phép.
  * Chất lượng sản phẩm tại thời điểm kiểm thử không ổn định.
