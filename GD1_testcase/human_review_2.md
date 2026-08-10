# BÁO CÁO: HUMAN REVIEW 2 — KIỂM TRA ĐIỀU KIỆN KIỂM THỬ (TEST CONDITIONS REVIEW)

* **Dự án**: IMS Recruitment - UC08
* **Người thực hiện**: Đỗ Đăng An (Group 5)
* **Giai đoạn**: Giai đoạn 1 (Thiết kế Test Case)
* **Tác vụ**: Đánh giá và kiểm duyệt chất lượng danh sách Test Conditions sinh bởi AI

---

## 1. CHECKLIST ĐÁNH GIÁ CHẤT LƯỢNG TEST CONDITIONS

Tôi đã tiến hành rà soát 12 điều kiện kiểm thử (Test Conditions) do AI sinh ra đối chiếu với tài liệu Use Case gốc và bảng phân tích rủi ro:

| Câu hỏi đánh giá | Trạng thái (ĐẠT / LỖI) | Ghi chú chi tiết |
| :--- | :---: | :--- |
| **1. Mỗi AC có đủ >= 2 conditions chưa?** | **ĐẠT** | Toàn bộ 8 Acceptance Criteria đều được phủ tối thiểu 2 conditions (đủ hướng positive và negative). |
| **2. Có condition nào viết quá chi tiết (thành test case) không?** | **ĐẠT** | Không. Các condition chỉ dừng lại ở mức định nghĩa "Điều kiện cần kiểm tra" (ví dụ: kiểm tra cập nhật thành công với email hợp lệ), không chứa các bước thực thi chi tiết. |
| **3. Có nhánh điều kiện nào bị bỏ sót không?** | **LỖI** | AI bỏ sót 2 nhánh biên quan trọng:<br>- Nhập số năm kinh nghiệm âm.<br>- Tải lên tệp CV quá dung lượng (lớn hơn 5MB). |
| **4. Có condition nào trùng lặp hoặc thừa không?** | **ĐẠT** | Không phát hiện trùng lặp. Các ID được tổ chức rõ ràng từ `COND_UC08_001` đến `COND_UC08_012`. |

---

## 2. THỐNG KÊ SỐ LIỆU ĐO LƯỜNG

* **Số lượng Test Conditions AI tự sinh ra**: 12 conditions.
* **Số lượng Test Conditions con người bổ sung/sửa đổi**: 2 conditions.
* **Các conditions được bổ sung thêm**:
  * `COND_UC08_013`: Kiểm tra việc xử lý ngoại lệ khi tải lên tệp CV lớn hơn 5MB (Negative).
  * `COND_UC08_014`: Kiểm tra validation dữ liệu đầu vào khi nhập số năm kinh nghiệm âm (Negative).

---

## 3. KẾT LUẬN
* Bộ Test Conditions sau khi qua khâu Human Review 2 đã đảm bảo tính bao phủ đầy đủ tất cả các nhánh rẽ và kiểm thử biên của Use Case UC08, sẵn sàng chuyển giao làm đầu vào để thiết kế Test Cases chi tiết ở Node tiếp theo.
