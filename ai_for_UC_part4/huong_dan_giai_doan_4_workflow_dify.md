# HƯỚNG DẪN CHI TIẾT: GIAI ĐOẠN 4 — WORKFLOW TẠO TEST REPORT & GO/NO-GO

* **Công cụ**: Dify
* **Kiến trúc**: Workflow thuần (Linear Workflow - Không sử dụng Agent)
* **Sản phẩm đầu ra**: Test Summary Report + Quyết định GO/NO-GO

---

## 1. VÌ SAO DÙNG WORKFLOW, KHÔNG DÙNG AGENT?

| Lý do | Giải thích chi tiết |
| :--- | :--- |
| **Bài toán tuyến tính** | Đọc dữ liệu $\rightarrow$ tính toán metrics $\rightarrow$ đối chiếu exit criteria $\rightarrow$ viết report. Mọi bước đều đã biết trước, không cần suy luận rẽ nhánh linh hoạt. |
| **Ràng buộc số liệu chặt chẽ** | Agent chạy 5 - 50 lệnh gọi sẽ làm tăng cơ hội gây sai lệch (trôi) số liệu. Workflow chỉ chạy 1 - 2 lệnh gọi cố định. |
| **Tính lặp lại cao (Reproducibility)** | Cùng một tập dữ liệu đầu vào bắt buộc phải cho ra cùng một kết quả báo cáo. Agent mỗi lần chạy sẽ ra một kiểu khác nhau. |
| **Dễ dàng truy vết khi xảy ra lỗi** | Dễ dàng xác định chính xác node nào sinh ra lỗi hoặc bịa số liệu. |

> **MẸO CHỐNG BỊA SỐ LIỆU (HALLUCINATION SANBOXING) — KHÔNG CẦN CODE**
> * **Nguyên tắc**: Nếu AI không được chạm vào các con số, nó không thể bịa ra số.
> * **Cách làm**: Khai báo các số liệu thành các **biến số độc lập (Number variables)** ở node **Start**. AI chỉ phụ trách viết lời văn nhận xét (không truyền biến số vào node LLM). Cuối cùng, dùng node **Template** để ghép số liệu từ biến và lời văn từ LLM lại với nhau. Số liệu đi thẳng từ ô nhập liệu đến báo cáo, hoàn toàn không đi qua AI.

---

## 2. SƠ ĐỒ WORKFLOW (4 NODES)

```mermaid
graph TD
    A[Node 1: START <br> Người nhập số liệu vào các biến riêng] --> B[Node 2: LLM <br> Chỉ viết nhận xét định tính - CẤM viết số]
    B --> C[Node 3: TEMPLATE <br> Ghép số liệu từ biến + lời văn từ LLM]
    C --> D[Node 4: END <br> Xuất Test Summary Report]
    D --> E[--- HUMAN REVIEW 5: Đối chiếu từng con số ---]
    E --> F[--- HUMAN QUYẾT ĐỊNH GO/NO-GO ---]
```

---

## 3. CẤU HÌNH CHI TIẾT TỪNG NODE

### NODE 1: START (Người nhập số liệu)
> Đây là node quan trọng nhất. Số liệu đầu vào phải lấy trực tiếp từ `execution_log.md` (kết quả chạy test thực tế ở Giai đoạn 2).

#### A. Biến số liệu (Kiểu: Number)
* `total_tc`: Tổng số test cases đã thiết kế.
* `executed`: Số test cases đã thực thi.
* `passed`: Số test cases có kết quả Pass.
* `failed`: Số test cases có kết quả Fail.
* `blocked`: Số test cases bị chặn (Block).
* `bug_critical`: Số lượng bug Critical còn mở.
* `bug_major`: Số lượng bug Major còn mở.
* `bug_minor`: Số lượng bug Minor còn mở.

#### B. Biến văn bản (Kiểu: Paragraph)
* `failed_list`: Danh sách các test case fail kèm mô tả lỗi ngắn gọn.
* `blocked_reason`: Lý do chi tiết các test case bị block.
* `exit_criteria`: Tiêu chí thoát (Exit Criteria) của dự án.
* `context`: Bối cảnh thực tế (môi trường sập bao lâu, nhân sự nghỉ, v.v.).

---

### NODE 2: LLM (Chỉ viết nhận xét định tính — CẤM VIẾT SỐ)
* **Model**: Model tầm trung (Medium-sized model - chỉ cần xử lý văn bản tốt, không cần model mạnh nhất).
* **Temperature**: `0.2` (đảm bảo tính nhất quán, hạn chế tối đa sự sáng tạo).
* **Max tokens**: `1500` (đảm bảo phần nhận xét ngắn gọn, súc tích).

#### A. Prompt (System)
```text
Bạn viết phần NHẬN XÉT cho Test Summary Report.

RÀNG BUỘC TUYỆT ĐỐI:
- KHÔNG viết bất kỳ CON SỐ cụ thể nào trong output.
- Nếu cần nhắc đến số liệu, dùng cách diễn đạt định tính: "phần lớn", "một số ít", "còn tồn đọng", "chưa đạt ngưỡng".
- KHÔNG tự tính toán bất cứ gì.
- KHÔNG tự quyết định GO/NO-GO. Nếu cần khuyến nghị, ghi rõ "ĐỀ XUẤT - chờ quyết định của người phụ trách".

CHỈ VIẾT 3 PHẦN:
1. Nhận xét tổng quan về chất lượng
2. Điểm đáng lo ngại nhất
3. Rủi ro còn tồn đọng nếu phát hành

Nếu thiếu thông tin để nhận xét -> ghi "[cần bổ sung]".
```

#### B. Prompt (User)
```text
Dữ liệu tham khảo (CHỈ để hiểu bối cảnh, KHÔNG chép số ra):

Test case fail:
{{#start.failed_list#}}

Lý do block:
{{#start.blocked_reason#}}

Tiêu chí thoát:
{{#start.exit_criteria#}}

Bối cảnh:
{{#start.context#}}

Chú ý: KHÔNG truyền các biến số (total_tc, passed...) vào node này. AI không thấy số thì không bịa được số.
```

---

### NODE 3: TEMPLATE (Ghép số liệu và lời văn)

#### Nội dung mẫu Template:
```markdown
# TEST SUMMARY REPORT - {{ uc_id }}

## 1. SỐ LIỆU THỰC THI
| Chỉ số | Giá trị |
| :--- | :---: |
| Tổng test case | {{ total_tc }} |
| Đã thực thi | {{ executed }} |
| Pass | {{ passed }} |
| Fail | {{ failed }} |
| Blocked | {{ blocked }} |

## 2. TÌNH TRẠNG BUG
| Mức độ | Số lượng còn mở |
| :--- | :---: |
| Critical | {{ bug_critical }} |
| Major | {{ bug_major }} |
| Minor | {{ bug_minor }} |

## 3. DANH SÁCH TEST CASE FAIL
{{ failed_list }}

## 4. TEST CASE BỊ BLOCK
{{ blocked_reason }}

## 5. NHẬN XÉT (AI viết)
{{ llm_comment }}

## 6. ĐÁNH GIÁ TIÊU CHÍ THOÁT
Tiêu chí của dự án:
{{ exit_criteria }}

| Tiêu chí | Mức mục tiêu | Thực tế | Đạt/Không |
| :--- | :---: | :---: | :---: |
| | | | |

> NGUỜI REVIEW TỰ ĐIỀN bảng trên bằng cách đối chiếu số liệu mục 1-2

## 7. QUYẾT ĐỊNH
- [ ] GO - đồng ý phát hành
- [ ] NO-GO - chưa phát hành
- [ ] GO with conditions - phát hành kèm điều kiện

Lý do quyết định: _________________________________
Người quyết định: ___________ Ngày: _________
```

> **VÌ SAO ĐỂ TRỐNG BẢNG EXIT CRITERIA Ở NODE TEMPLATE?**
> * Đây là **CHỦ Ý THIẾT KẾ**. Việc đối chiếu tiêu chí thoát là bước tư duy nghiệp vụ quan trọng. Việc bắt buộc người duyệt (Human) tự đối chiếu giúp nhớ sâu hơn là để AI làm hộ hoàn toàn. Đồng thời tránh việc AI tự động đánh giá sai lệch các tiêu chí nghiệp vụ phức tạp.

---

### NODE 4: END (Xuất báo cáo)
* **Biến đầu ra**: `report_file` lấy giá trị từ `{{#template.output#}}`.

---

## 4. QUY TRÌNH HẬU WORKFLOW (HUMAN IN THE LOOP)

### HR 5: Human Review — Đối chiếu số liệu
* [ ] Đối chiếu **TỪNG** con số trong báo cáo với dữ liệu gốc của Giai đoạn 2.
* [ ] Kiểm tra xem phần nhận xét của AI có bị lọt con số cụ thể nào không (yêu cầu tuyệt đối không có số).
* [ ] Kiểm tra xem AI có tự quyết định GO/NO-GO hay không (AI không được phép tự quyết).
* [ ] Kiểm tra lời văn của AI có bị "tô hồng" thực trạng quá mức hay không.
* [ ] **Tự tính toán** các chỉ số *Pass rate*, *Execution rate* và tự tay điền vào bảng **Exit Criteria**.
* [ ] Tự đánh giá xem từng tiêu chí thoát là **ĐẠT** hay **KHÔNG ĐẠT**.

### HR 6: Human Quyết định — GO / NO-GO
> **AI không được phép đưa ra quyết định này.** Quyết định GO/NO-GO mang trách nhiệm pháp lý và kinh doanh nặng nề. AI chỉ dừng lại ở mức đề xuất. Người phê duyệt (Human Lead) chịu trách nhiệm hoàn toàn.

#### Các câu hỏi người duyệt cần tự trả lời trước khi quyết định:
1. Tất cả tiêu chí thoát của dự án đã **ĐẠT** hết chưa?
2. Còn bug Critical/Blocker nào đang mở hay không?
3. Các test case chưa chạy có thuộc chức năng cốt lõi hay không?
4. Rủi ro nếu phát hành: ai bị ảnh hưởng trực tiếp và mức độ ảnh hưởng thế nào?
5. Có phương án khắc phục tạm thời (workaround) khả thi cho các lỗi còn tồn tại không?
6. Nếu chọn *GO with conditions* (phát hành kèm điều kiện), điều kiện cụ thể bắt buộc là gì?

#### Form ghi nhận quyết định:
* **Quyết định**: GO / NO-GO / GO with conditions
* **Lý do quyết định**: Dựa trên tiêu chí cụ thể nào, số liệu thực tế nào.
* **Điều kiện kèm theo (nếu có)**: Ví dụ: *"phải vá lỗi Critical bảo mật API trước khi triển khai lên production"*.
* **Yếu tố AI không biết mà bạn dùng để quyết định**: Ví dụ: *"Cam kết thời gian bàn giao hợp đồng với khách hàng"*, *"Lịch release của toàn bộ hệ thống lớn"*, v.v.

*(Mục này chứng minh việc bạn hiểu rõ giới hạn thông tin của AI và tầm quan trọng của bối cảnh thực tế do con người nắm giữ).*
