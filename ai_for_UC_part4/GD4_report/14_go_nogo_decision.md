# BIÊN BẢN QUYẾT ĐỊNH GO/NO-GO — 14_go_nogo_decision.md

## 1. Thông tin chung
- **Dự án**: Mock Project - UC08 Edit Candidate Information
- **Người đánh giá & quyết định**: Đỗ Đăng An (QA Lead)
- **Ngày đánh giá**: 2026-08-10

## 2. Đối chiếu Tiêu chí Thoát (Exit Criteria)
| Tiêu chí | Mức mục tiêu | Thực tế | Đạt/Không |
| :--- | :--- | :--- | :--- |
| **1. 100% P0/P1 đã thực thi** | 100% P0/P1 | ĐẠT (100% P0/P1 đã thực thi) | **ĐẠT** |
| **2. Tỷ lệ Pass rate** | >= 90% | 59.46% | **KHÔNG ĐẠT** |
| **3. Số bug Critical/Major còn mở** | 0 | 1 Critical, 6 Major | **KHÔNG ĐẠT** |

## 3. Quyết định cuối cùng
### **NO-GO** (Không đồng ý phát hành bản build hiện tại)

## 4. Lý do chi tiết & Phân tích rủi ro
1. **Chất lượng chưa đạt yêu cầu**: Tỷ lệ Pass Rate quá thấp (59.46%) so với tiêu chuẩn bàn giao (90%).
2. **Lỗi bảo mật trạng thái**: Lỗi `BUG-ACTUAL-010` (Critical) cho phép cập nhật trạng thái ứng viên trực tiếp qua API (PUT request) mà không qua kiểm tra quyền (lỗ hổng bảo mật nghiêm trọng).
3. **Lỗi khóa cứng thông tin liên lạc**: Lỗi `BUG-ACTUAL-001` và `BUG-ACTUAL-004` (Major) khóa cứng trường Phone và Email ở trạng thái chỉ đọc, khiến người dùng hoàn toàn không thể chỉnh sửa thông tin liên hệ của ứng viên.
4. **Lỗi hệ thống nghiêm trọng**: Lỗi `BUG-ACTUAL-007` (Major) gây sập hệ thống (Internal Server Error 500) khi tải lên file CV > 5MB, ảnh hưởng nghiêm trọng đến độ ổn định của dịch vụ.

## 5. Kế hoạch hành động đề xuất
- Trả bản build về cho đội Phát triển (Dev Team) để sửa đổi ngay lập tức toàn bộ các lỗi Critical và Major.
- Tiến hành kiểm thử hồi quy (Regression Test) sau khi nhận bản vá tiếp theo.
