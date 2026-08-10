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
| **Critical** | 0 |
| **Major** | 6 |
| **Medium** | 1 |
| **Minor** | 3 |

## 3. DANH SÁCH TEST CASE FAIL

- **TC_UC08_009** (`BUG-ACTUAL-002`): **Lỗi đặc tả**: Trường Status hiển thị ở dạng select dropdown cho phép chỉnh sửa thay vì nhãn chỉ đọc.
- **TC_UC08_011** (`BUG-ACTUAL-010`): **Lỗi bảo mật API**: API cho phép thay đổi Status trực tiếp qua PUT request.
- **TC_UC08_015** (`BUG-ACTUAL-004`): **Lỗi chức năng**: Trường Email bị khóa cứng (read-only/disabled), không cho phép chỉnh sửa thủ công.
- **TC_UC08_016** (`BUG-ACTUAL-004`): **Lỗi chức năng**: Trường Email bị khóa cứng (read-only/disabled), không thể nhập kiểm thử email sai định dạng.
- **TC_UC08_017** (`BUG-ACTUAL-004`): **Lỗi chức năng**: Trường Email bị khóa cứng (read-only/disabled), không thể nhập kiểm thử email trùng lặp.
- **TC_UC08_018** (`BUG-ACTUAL-001`): **Lỗi chức năng**: Trường Phone number bị khóa cứng (read-only/disabled), không cho phép chỉnh sửa thủ công.
- **TC_UC08_019** (`BUG-ACTUAL-001`): **Lỗi chức năng**: Trường Phone number bị khóa cứng (read-only/disabled), không thể nhập kiểm thử phone chứa ký tự chữ.
- **TC_UC08_020** (`BUG-ACTUAL-001`): **Lỗi chức năng**: Trường Phone number bị khóa cứng (read-only/disabled), không thể nhập kiểm thử phone ngắn.
- **TC_UC08_021** (`BUG-ACTUAL-001`): **Lỗi chức năng**: Trường Phone number bị khóa cứng (read-only/disabled), không thể nhập kiểm thử phone dài.
- **TC_UC08_029** (`BUG-ACTUAL-006`): **Lỗi chức năng**: Khi chỉnh sửa thông tin, hệ thống cho phép tải lên CV mới nhưng khi bấm nút xóa/gỡ tệp CV hiện tại thì không xóa được (vẫn giữ nguyên CV cũ).
- **TC_UC08_031** (`BUG-ACTUAL-007`): **Lỗi hệ thống**: Hệ thống crash báo lỗi 500 (Internal Server Error) khi tải lên tệp CV lớn hơn 5MB.
- **TC_UC08_033** (`BUG-ACTUAL-009`): **Lỗi điều hướng**: Nút Cancel không chuyển hướng về trang chi tiết (khi vào từ details) mà chuyển về danh sách.
- **TC_UC08_034** (`BUG-ACTUAL-003`): **Lỗi UI**: Breadcrumb hiển thị sai cấu trúc phân cấp khi vào từ trang chi tiết ứng viên.
- **TC_UC08_035** (`BUG-ACTUAL-008`): **Lỗi điều hướng**: Các phần tử trên Breadcrumb hiển thị dạng text tĩnh, không có link liên kết để click điều hướng.
- **TC_UC08_036** (`BUG-ACTUAL-005`): **Lỗi UI**: Breadcrumb hiển thị sai cấu trúc phân cấp khi vào từ trang danh sách.

## 4. TEST CASE BỊ BLOCK

Không có (0 test cases bị block)

## 5. NHẬN XÉT (AI viết - Không chứa số liệu cứng)

Dưới góc độ của một Senior QA Lead, tôi xin đưa ra nhận xét định tính về chất lượng kiểm thử cho chức năng UC08 Edit Candidate như sau:

1. Nhận xét tổng quan về chất lượng
Chất lượng hiện tại của chức năng chỉnh sửa thông tin ứng viên chưa đạt yêu cầu để đưa vào môi trường sản phẩm. Quá trình kiểm thử đã ghi nhận nhiều lỗi nghiêm trọng phân bổ đều ở các tầng, từ giao diện người dùng, logic nghiệp vụ, cơ chế điều hướng cho đến tính ổn định của hệ thống. Việc các trường thông tin cốt lõi bị khóa cứng bất thường cùng với sự thiếu đồng bộ trong cơ chế xử lý dữ liệu cho thấy sản phẩm chưa được kiểm tra kỹ lưỡng trước khi bàn giao, đồng thời khâu kiểm soát chất lượng ở các bản dựng trước đó còn lỏng lẻo.

2. Điểm đang lo ngại nhất
- **Lỗi kiểm soát trạng thái và phân quyền dữ liệu:** Vấn đề lớn nhất nằm ở sự bất đồng bộ giữa giao diện và tầng API đối với trường Status. Việc giao diện hiển thị trường này dạng cho phép chỉnh sửa, kết hợp với lỗ hổng ở API cho phép thay đổi trực tiếp trạng thái qua yêu cầu PUT, tạo ra rủi ro rất lớn về toàn vẹn dữ liệu quy trình tuyển dụng.
- **Sự cố đóng băng các trường định danh:** Các trường thông tin định danh quan trọng như Email và Số điện thoại bị khóa cứng hoàn toàn thay vì hỗ trợ chỉnh sửa theo đúng thiết kế, khiến cho toàn bộ các kịch bản kiểm thử về xác thực định dạng, kiểm tra tính duy nhất (unique) hay kiểm tra dữ liệu đầu vào không thể thực thi. 
- **Độ ổn định của hệ thống:** Hệ thống dễ dàng bị sập (lỗi Server Error) khi chịu tải dung lượng tệp tin đính kèm vượt mức cho phép, phản ánh việc thiếu cơ chế bắt lỗi ngoại lệ và giới hạn kích thước tệp ở phía máy khách.

3. Rủi ro còn tồn odọng nếu phát hành
- **Rủi ro về bảo mật và tính toàn vẹn nghiệp vụ:** Người dùng hoặc kẻ tấn công có thể lợi dụng lỗ hổng API để can thiệp trái phép vào trạng thái của ứng viên, làm sai lệch kết quả quy trình tuyển dụng mà không bị hệ thống chặn lại.
- **Rủi ro trải nghiệm người dùng (UX):** Các lỗi về điều hướng (nút hủy thao tác sai đích), lỗi cấu trúc phân cấp và hiển thị của Breadcrumb làm gián đoạn luồng thao tác tự nhiên của người dùng, gây cảm giác khó chịu và bối rối khi sử dụng hệ thống.
- **Rủi ro vận hành:** Việc không thể gỡ bỏ hoặc cập nhật tệp CV hiện tại, cùng với việc các trường thông tin liên lạc bị khóa cứng sẽ làm gián đoạn công việc thực tế của nhà tuyển dụng khi họ cần cập nhật thông tin mới chính xác cho ứng viên, dẫn đến việc phải sử dụng cácworkaround thủ công kém hiệu quả hoặc làm sai lệch dữ liệu hồ sơ.

**Đề xuất:** **HOÃN PHÁT HÀNH** chức năng này cho đến khi đội ngũ phát triển khắc phục triệt để các lỗi bảo mật API, khôi phục đúng logic nghiệp vụ của các trường dữ liệu và xử lý dứt điểm các sự cố liên quan đến hệ thống và điều hướng.

## 6. ĐÁNH GIÁ TIÊU CHÍ THOÁT

Tiêu chí của dự án:
- 100% P0/P1 phải thực thi.
- Tỷ lệ Pass rate >= 90%.
- Không còn bug Critical/Major mở.

| Tiêu chí | Mức mục tiêu | Thực tế | Đạt/Không |
| :--- | :--- | :--- | :--- |
| **1. 100% P0/P1 đã thực thi** | 100% P0/P1 | ĐẠT (100% P0/P1 đã thực thi) | **ĐẠT** |
| **2. Tỷ lệ Pass rate** | >= 90% | 59.46% | **KHÔNG ĐẠT** |
| **3. Số bug Critical/Major còn mở** | 0 | 0 Critical, 6 Major | **KHÔNG ĐẠT** |

## 7. QUYẾT ĐỊNH

- [ ] GO        - đồng ý phát hành
- [x] NO-GO     - chưa phát hành
- [ ] GO with conditions - phát hành kèm điều kiện

**Lý do quyết định**: Tỷ lệ Pass rate thực tế chỉ đạt 59.46%, thấp hơn nhiều so với mục tiêu yêu cầu (90%). Đồng thời hệ thống còn tồn đọng 0 bug Critical và 6 bug Major chưa được khắc phục.

Người quyết định: Đỗ Đăng An           Ngày: 2026-08-09
