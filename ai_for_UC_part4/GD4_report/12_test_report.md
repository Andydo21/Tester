# TEST SUMMARY REPORT - UC08

## 1. SỐ LIỆU THỰC THI

| Chỉ số | Giá trị |
| :--- | :--- |
| **Tổng test case** | 37 |
| **Đã thực thi** | 37 |
| **Pass** | 22 |
| **Fail** | 15 |
| **Blocked** | 0 |

## 2. TÌNH TRẠNG BUG

| Mức độ | Số lượng còn mở |
| :--- | :--- |
| **Critical** | 1 |
| **Major** | 6 |
| **Medium** | 2 |
| **Minor** | 1 |

## 3. DANH SÁCH TEST CASE FAIL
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

## 4. TEST CASE BỊ BLOCK
Không có (0 test cases bị block)

## 5. NHẬN XÉT (AI viết - Không chứa số liệu cứng)
### 1. Nhận xét tổng quan về chất lượng

Chất lượng của sản phẩm trong đợt kiểm thử này chưa đạt trạng thái ổn định cần thiết và chưa đáp ứng đầy đủ các tiêu chí nghiệm thu đề ra. Phần lớn các kịch bản kiểm thử quan trọng liên quan đến luồng nghiệp vụ cốt lõi đều gặp lỗi hoặc không thể thực hiện trọn vẹn do sự cố khóa cứng dữ liệu đầu vào. Tỷ lệ vượt qua kiểm thử của hệ thống hiện tại chưa đạt ngưỡng tiêu chuẩn để đảm bảo vận hành an toàn. Việc tồn đọng các lỗi nghiêm trọng ở cả phía giao diện người dùng và hệ thống xử lý phía sau cho thấy sản phẩm cần được cải thiện đáng kể trước khi đưa vào sử dụng thực tế.

---

### 2. Điểm đang lo ngại nhất

*   **Lỗ hổng kiểm soát trạng thái ở hệ thống phía sau (backend) và giao diện (frontend):** Hệ thống đang cho phép cập nhật trực tiếp trạng thái thông qua yêu cầu gửi thẳng lên hệ thống phía sau mà không có sự kiểm soát chặt chẽ, đồng thời giao diện hiển thị sai định dạng cho phép người dùng can thiệp trực tiếp vào thông tin này. Điều này vi phạm nghiêm trọng quy trình bảo mật và luồng nghiệp vụ chuẩn.
*   **Sự cố sập hệ thống nghiêm trọng:** Hệ thống phản hồi lỗi máy chủ và ngừng hoạt động hoàn toàn khi người dùng tải lên tệp tin hồ sơ có dung lượng vượt quá giới hạn cho phép, thay vì xử lý lỗi an toàn và hiển thị thông báo hướng dẫn thân thiện.
*   **Bế tắc trong việc cập nhật và kiểm thử thông tin:** Các trường thông tin liên lạc thiết yếu như số điện thoại và thư điện tử bị khóa cứng hoàn toàn, khiến người dùng không thể chỉnh sửa và đội ngũ kiểm thử không thể xác minh các kịch bản kiểm tra định dạng dữ liệu đầu vào. Ngoài ra, tính năng quản lý tệp đính kèm hoạt động không chính xác khi không thể gỡ bỏ tệp hồ sơ cũ.
*   **Trải nghiệm điều hướng không đồng nhất:** Các lỗi liên quan đến thanh điều hướng hiển thị sai cấu trúc phân cấp, thiếu liên kết chuyển hướng và nút hủy hướng sai trang gây ảnh hưởng tiêu cực đến luồng trải nghiệm chung của người dùng.

---

### 3. Rủi ro còn tồn đọng nếu phát hành

*   **Rủi ro về bảo mật và tính toàn vẹn dữ liệu:** Việc thiếu kiểm soát ở hệ thống phía sau có thể bị lợi dụng để thay đổi trái phép trạng thái của hồ sơ ứng viên, phá vỡ quy trình vận hành chuẩn của doanh nghiệp.
*   **Rủi ro gián đoạn dịch vụ:** Việc hệ thống bị sập hoàn toàn khi gặp tệp tin dung lượng lớn có thể dẫn đến việc gián đoạn dịch vụ liên tục, ảnh hưởng trực tiếp đến uy tín của hệ thống tuyển dụng.
*   **Chất lượng dữ liệu đầu vào suy giảm:** Khi các trường thông tin liên hệ được mở khóa sau này mà không qua kiểm thử kỹ lưỡng về định dạng và tính trùng lặp, hệ thống sẽ đối mặt với rủi ro nhận dữ liệu sai lệch, rác hoặc trùng lặp trên diện rộng.
*   **Phản hồi tiêu cực từ người dùng:** Việc không thể xóa tệp đính kèm cũ hoặc điều hướng sai lệch sẽ gây ra sự ức chế lớn cho người sử dụng cuối trong quá trình tương tác thực tế.
*   **ĐỀ XUẤT - cho quyết định của người phụ trách:** Khuyến nghị **HOÃN** việc phát hành phiên bản hiện tại. Cần yêu cầu đội ngũ phát triển khắc phục triệt để các lỗi hệ thống nghiêm trọng, lỗ hổng cập nhật trạng thái ở phía sau và mở khóa các trường thông tin liên lạc để hoàn thiện công tác kiểm thử chất lượng trước khi có đánh giá tiếp theo.

## 6. ĐÁNH GIÁ TIÊU CHÍ THOÁT
Tiêu chí của dự án:
- 100% P0/P1 phải thực thi.
- Tỷ lệ Pass rate >= 90%.
- Không còn bug Critical/Major mở.

| Tiêu chí | Mức mục tiêu | Thực tế | Đạt/Không |
| :--- | :--- | :--- | :--- |
| **1. 100% P0/P1 đã thực thi** | 100% P0/P1 | ĐẠT (100% P0/P1 đã thực thi) | **ĐẠT** |
| **2. Tỷ lệ Pass rate** | >= 90% | 59.46% | **KHÔNG ĐẠT** |
| **3. Số bug Critical/Major còn mở** | 0 | 1 Critical, 6 Major | **KHÔNG ĐẠT** |

## 7. QUYẾT ĐỊNH
- [ ] GO        - đồng ý phát hành
- [x] NO-GO     - chưa phát hành
- [ ] GO with conditions - phát hành kèm điều kiện

**Lý do quyết định**: Tỷ lệ Pass rate thực tế chỉ đạt 59.46% (thấp hơn nhiều so với mục tiêu 90%). Đồng thời hệ thống vẫn còn tồn đọng 1 lỗi Critical (lỗ hổng API cập nhật status) và 6 lỗi Major chưa được khắc phục.

Người quyết định: Đỗ Đăng An           Ngày: 2026-08-10
