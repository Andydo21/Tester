# BÁO CÁO: HUMAN REVIEW 1 — ĐÁNH GIÁ ĐIỂM MƠ HỒ (AMBIGUITY REVIEW)

* **Dự án**: IMS Recruitment - UC08
* **Người thực hiện**: Đỗ Đăng An (Group 5)
* **Giai đoạn**: Giai đoạn 1 (Thiết kế Test Case)
* **Tác vụ**: Đọc, phản biện và trả lời điểm mơ hồ của tài liệu đặc tả (Use Case UC08)

---

## 1. ĐÁNH GIÁ VÀ TRẢ LỜI CÁC ISSUE DO AI PHÁT HIỆN

Dưới đây là phần đánh giá tính hợp lệ và phản hồi (đóng vai BA) đối với 6 điểm mơ hồ do AI phát hiện tại `01_ambiguity_analysis.md`:

| # | Điểm mơ hồ (AI phát hiện) | Đánh giá | Trả lời từ BA (Con người làm rõ) |
| :---: | :--- | :---: | :--- |
| **1** | Mâu thuẫn thuộc tính trường Status (Label vs Combo-box) | **HỢP LỆ** | Trường **Status** hiển thị dưới dạng **Label (chỉ đọc)**. Hình ảnh Combo-box trong mockup là thiết kế cũ chưa cập nhật. |
| **2** | Mô tả nút "Assign me" khó hiểu ("cho phép sửa đổi dữ liệu") | **HỢP LỆ** | Mô tả bị viết sai. Nút **Assign me** chỉ thực hiện gán tự động Recruiter là tài khoản đang đăng nhập, không có nhập liệu. |
| **3** | Post-condition chỉ dừng ở hiển thị màn hình, không kết thúc ở Submit | **HỢP LỆ** | Post-condition chính xác là: **"Candidate information is updated successfully in the system database."** |
| **4** | Basic Flow gộp cả bước Login và Click menu | **HỢP LỆ** | Đúng. Lược bỏ bước Đăng nhập khỏi Basic Flow và chuyển thành điều kiện tiền quyết (Pre-conditions). |
| **5** | Mâu thuẫn mã lỗi khi để trống trường và Submit (ME002 vs ME013) | **HỢP LỆ** | Khi để trống trường bắt buộc $\rightarrow$ show **ME002**. Mã **ME013** chỉ hiển thị khi có lỗi kết nối hệ thống/DB lúc lưu dữ liệu. |
| **6** | Cơ chế nhập liệu của trường Skills (Combo-box vs Tag input) | **HỢP LỆ** | Trường **Skills** là **Multi-select dropdown**. Các giá trị đã chọn hiển thị dưới dạng tag có nút "x" để người dùng xóa nhanh. |

---

## 2. CÁC ĐIỂM MƠ HỒ DO CON NGƯỜI TỰ TÌM THÊM (HUMAN FINDINGS)

AI đã bỏ sót một số điểm mơ hồ quan trọng về mặt nghiệp vụ sau:
1. **Quy định về định dạng Số điện thoại (Phone)**: Tài liệu Use Case chỉ ghi là trường bắt buộc nhập nhưng không nêu rõ độ dài (9 hay 11 số) và có cho phép nhập ký tự chữ hay không.
   * *BA Làm rõ*: Phone chỉ nhận ký tự số, độ dài từ 9 đến 11 ký tự.
2. **Quy định về trùng lặp Email**: Không ghi rõ hệ thống sẽ làm gì nếu người dùng đổi email của ứng viên trùng với một ứng viên khác đã có sẵn trên hệ thống.
   * *BA Làm rõ*: Hệ thống phải báo lỗi trùng lặp và chặn lưu (Mã lỗi: **ME004: Email already exists**).
3. **Giới hạn kích thước file đính kèm (CV)**: Tài liệu chỉ ghi là cho phép đính kèm tệp nhưng không giới hạn dung lượng và định dạng cho phép.
   * *BA Làm rõ*: Chỉ cho phép tệp `.pdf, .doc, .docx` có dung lượng tối đa là 5MB.

---

## 3. KẾT LUẬN
* **Đánh giá AI**: AI phát hiện đúng 100% các điểm mâu thuẫn cơ bản trong tài liệu đặc tả, đạt hiệu quả cao trong rà soát tĩnh.
* **Vai trò con người**: Phát hiện thêm các lỗi logic sâu về mặt nghiệp vụ kiểm thử biên (độ dài số điện thoại, giới hạn file, kiểm tra trùng lặp) giúp bộ Test Case thiết kế sau đó bao phủ tốt hơn.
