# HƯỚNG DẪN THỰC THI KIỂM THỬ THỦ CÔNG (GIAI ĐOẠN 2 - MANUAL TEST)

> **Mục tiêu:** Thực thi thủ công bộ testcase đã chốt ở Giai đoạn 1 và lập tài liệu báo cáo kết quả kiểm thử.
> **Sản phẩm đầu ra:** Các tệp báo cáo kết quả thực thi trong thư mục `ai_for_UC_part2/`.

---

## 1. CÁC TỆP SẢN PHẨM BẮT BUỘC

Học viên phải hoàn thành và đặt các tệp sau vào thư mục `ai_for_UC_part2/`:

1. **`execution_log.md`**: Nhật ký thực thi chi tiết của từng test case.
2. **`bug_list.md`**: Danh sách tất cả lỗi (bugs) phát hiện được trong quá trình chạy thủ công.
3. **`environment_info.md`**: Thông tin chi tiết về môi trường kiểm thử (cấu hình phần cứng, phần mềm, trình duyệt, phiên bản hệ thống, ngày chạy).
4. **`/screenshots/`**: Thư mục chứa bằng chứng ảnh chụp (screenshots) chứng minh việc kiểm thử bị thất bại (mỗi bug hoặc test case FAIL phải có tối thiểu 1 ảnh bằng chứng rõ ràng).

---

## 2. HƯỚNG DẪN TRÌNH BÀY BÁO CÁO

### A. Tệp `execution_log.md`
Phải chứa bảng tổng hợp kết quả (Pass/Fail/Blocked) ở phần đầu và danh sách chi tiết ở phần sau:
* **Tóm tắt Metrics:**
  * Tổng số Test Cases: ...
  * Số lượng Pass: ...
  * Số lượng Fail: ...
  * Số lượng Blocked: ...
  * Tỷ lệ Pass Rate (%): `(Pass / Tổng) * 100`
* **Bảng chi tiết:**
  | Test Case ID | Summary | Result (Pass/Fail/Blocked) | Bug ID (Nếu Fail) | Note |
  | :--- | :--- | :--- | :--- | :--- |

### B. Tệp `bug_list.md`
Mỗi lỗi phát hiện được phải được ghi nhận rõ ràng:
* **Cấu trúc Bug Report:**
  1. **Bug ID:** Đánh số thứ tự (ví dụ: `BUG-01`, `BUG-02`).
  2. **Tiêu đề (Summary):** Ngắn gọn, nêu rõ hành vi lỗi xảy ra ở đâu, trong điều kiện nào.
  3. **Mức độ nghiêm trọng (Severity):** Critical / High / Medium / Low.
  4. **Các bước tái hiện (Steps to Reproduce):** Rõ ràng để người khác có thể làm theo.
  5. **Kết quả thực tế (Actual Result) vs Kết quả mong đợi (Expected Result).**
  6. **Đường dẫn ảnh bằng chứng (Screenshot link).**

### C. Tệp `environment_info.md`
Nêu rõ thông tin cấu hình phục vụ đối soát kiểm thử:
* URL hệ thống kiểm thử
* Hệ điều hành (OS) và phiên bản
* Trình duyệt sử dụng (Chrome/Firefox/Edge...) và phiên bản cụ thể
* Tài khoản kiểm thử sử dụng
* Ngày bắt đầu và hoàn thành thực thi

---

## 3. QUY TRÌNH HUMAN REVIEW (GIAI ĐOẠN 2)
Trước khi đóng gói kết quả Giai đoạn 2, học viên cần tự kiểm tra các điểm sau:
- [ ] Kiểm tra tính nhất quán về số lượng: Số lượng test case FAIL trong `execution_log.md` phải khớp chính xác với số lượng bug ghi nhận trong `bug_list.md`.
- [ ] Đảm bảo 100% test case FAIL có đính kèm ảnh chụp bằng chứng trong thư mục `screenshots/` và đường dẫn ảnh hoạt động bình thường.
- [ ] Không có thông tin nhạy cảm của khách hàng hoặc dự án thật bị lộ trong logs/ảnh chụp (Tuân thủ Anonymization Checklist).
