# DỮ LIỆU ĐẦU VÀO DIFY WORKFLOW GIAI ĐOẠN 4 (UC08 - EDIT CANDIDATE)

Bạn có thể copy và paste trực tiếp từng phần dưới đây vào các ô nhập liệu tương ứng ở node **Start** trên giao diện Dify:

---

### 1. BẢNG SỐ LIỆU (Kiểu: Number)

| Tên biến trên Dify | Giá trị nhập | Ghi chú |
| :--- | :---: | :--- |
| `total_tc` | **37** | Tổng số test cases |
| `executed` | **37** | Số TC đã chạy |
| `passed` | **22** | Số TC pass |
| `failed` | **15** | Số TC fail |
| `blocked` | **0** | Số TC bị block |
| `bug_critical` | **0** | Số bug Critical |
| `bug_major` | **6** | Số bug Major |
| `bug_minor` | **4** | Số bug Minor + Medium (gộp lại vì Dify chỉ có 3 mức) |

*(Lưu ý: Nếu Dify workflow của bạn có ô nhập cho `bug_medium`, hãy nhập `bug_medium` = **1**, và `bug_minor` = **3**).*

---

### 2. BIẾN VĂN BẢN (Kiểu: Paragraph)

#### Biến: `failed_list`
```markdown
- **TC_UC08_009** (`BUG-ACTUAL-002`): Trường Status hiển thị ở dạng select dropdown cho phép chỉnh sửa thay vì nhãn chỉ đọc (Read-only).
- **TC_UC08_011** (`BUG-ACTUAL-010`): API backend chấp nhận cập nhật giá trị Status ứng viên trực tiếp qua HTTP PUT request.
- **TC_UC08_015** (`BUG-ACTUAL-004`): Trường Email bị khóa cứng (read-only/disabled), không cho phép chỉnh sửa thủ công.
- **TC_UC08_016** (`BUG-ACTUAL-004`): Trường Email bị khóa cứng, không thể nhập kiểm thử email sai định dạng.
- **TC_UC08_017** (`BUG-ACTUAL-004`): Trường Email bị khóa cứng, không thể nhập kiểm thử email trùng lặp.
- **TC_UC08_018** (`BUG-ACTUAL-001`): Trường Phone number bị khóa cứng (read-only/disabled), không cho phép chỉnh sửa thủ công.
- **TC_UC08_019** (`BUG-ACTUAL-001`): Trường Phone number bị khóa cứng, không thể nhập kiểm thử phone chứa ký tự chữ.
- **TC_UC08_020** (`BUG-ACTUAL-001`): Trường Phone number bị khóa cứng, không thể nhập kiểm thử phone ngắn hơn quy định.
- **TC_UC08_021** (`BUG-ACTUAL-001`): Trường Phone number bị khóa cứng, không thể nhập kiểm thử phone dài quá quy định.
- **TC_UC08_029** (`BUG-ACTUAL-006`): Khi chỉnh sửa thông tin, hệ thống cho phép tải lên CV mới nhưng khi bấm nút xóa/gỡ tệp CV hiện tại thì không xóa được (vẫn giữ nguyên CV cũ).
- **TC_UC08_031** (`BUG-ACTUAL-007`): Hệ thống crash báo lỗi 500 (Internal Server Error) khi tải lên tệp CV lớn hơn 5MB.
- **TC_UC08_033** (`BUG-ACTUAL-009`): Nút Cancel không chuyển hướng về trang chi tiết (khi vào từ details) mà chuyển về danh sách ứng viên.
- **TC_UC08_034** (`BUG-ACTUAL-003`): Breadcrumb hiển thị sai cấu trúc phân cấp khi vào từ trang chi tiết ứng viên.
- **TC_UC08_035** (`BUG-ACTUAL-008`): Các phần tử trên Breadcrumb hiển thị dạng text tĩnh, không có link liên kết để click điều hướng.
- **TC_UC08_036** (`BUG-ACTUAL-005`): Breadcrumb hiển thị sai cấu trúc phân cấp khi vào từ trang danh sách.
```

#### Biến: `blocked_reason`
```text
Không có (0 test cases bị block)
```

#### Biến: `exit_criteria`
```text
- 100% P0/P1 phải thực thi.
- Tỷ lệ Pass rate >= 90%.
- Không còn bug Critical/Major mở.
```

#### Biến: `context`
```text
Kiểm thử tự động bằng Playwright trên môi trường Staging với tài khoản Admin. Môi trường kiểm thử hoạt động ổn định nhưng hệ thống có nhiều lỗi chức năng nghiêm trọng ảnh hưởng đến luồng nghiệp vụ Edit Candidate.
```
