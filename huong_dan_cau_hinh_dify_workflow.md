# HƯỚNG DẪN CẤU HÌNH HYBRID WORKFLOW SINH TEST CASE (DIFY)

> **Công cụ:** Dify  
> **Kiến trúc:** Hybrid (Workflow xương sống + 1 Agent node)  
> **Sản phẩm đầu ra:** Bộ file Markdown kiểm thử chuẩn  

---

## 1. TỔNG QUAN SO ĐỒ WORKFLOW (7 NODES / 9 BƯỚC)

1. **[1] START:** Nhận tài liệu Use Case markdown (`uc_document`), mã Use Case (`uc_id`), và format test case chuẩn (`tc_format`).
2. **[2] AGENT:** Tìm điểm mơ hồ trong tài liệu Use Case (Tự lặp với ReAct Strategy) `<<< AGENT NODE`.
   * *--- HUMAN REVIEW 1 (Thực hiện ngoài workflow): Đọc và phản biện điểm mơ hồ ---*
3. **[3] LLM:** Phân tích Business Rules + Đánh giá Rủi ro (Risk).
4. **[4] IF/ELSE:** Quality Gate: Kiểm tra output của Node 3 xem có sinh đủ nội dung Risk Level hay không.
5. **[5] LLM:** Sinh Test Conditions dựa trên Use Case và Business Rules + Risk.
   * *--- HUMAN REVIEW 2 (Thực hiện ngoài workflow): Kiểm tra danh sách Test Conditions ---*
6. **[6] LLM:** Sinh Test Cases chi tiết + Gán Priority dựa trên Risk.
7. **[7] LLM:** AI SELF-REVIEW (AI tự soi và tự phản biện lại bộ Test Case đã sinh).
8. **[8] TEMPLATE:** Ghép tất cả kết quả từ các bước thành file Markdown hoàn chỉnh.
9. **[9] END:** Xuất file Markdown kết quả `--- HUMAN REVIEW 3 ---`.

---

## 2. CẤU HÌNH CHI TIẾT TỪNG NODE TẠI DIFY

---

### NODE 1: START (Nhận đầu vào)

**Các biến cần khai báo:**

| Tên biến | Kiểu dữ liệu | Bắt buộc | Nội dung nhập |
| :--- | :--- | :---: | :--- |
| `uc_document` | Paragraph | Có | Dán toàn bộ nội dung `UC.md` đã làm sạch |
| `uc_id` | Short Text | Có | Mã UC (Ví dụ: `UC01`, `UC08`) |
| `tc_format` | Paragraph | Có | Dán format test case chuẩn |

---

### NODE 2: AGENT (Tìm điểm mơ hồ trong tài liệu)

#### Thông số cấu hình:
* **Agent Strategy:** ReAct (Hợp với task suy luận nhiều vòng)
* **Model:** Model mạnh nhất có sẵn (Cần khả năng suy luận tốt)
* **Temperature:** `0.3` (Cần chút linh hoạt để nghĩ ra góc soi mới)
* **Max Iterations:** `4 - 6` (Giới hạn vòng lặp — chống chạy vô hạn tốn tiền)
* **Max Tokens:** `3000`
* **Tools:** Không cần gán tool (Agent tự lặp suy luận trên tài liệu)

#### Instruction (Dán vào ô Hướng dẫn Agent):
```text
Bạn là Senior Test Analyst rà soát chất lượng tài liệu đặc tả.

MỤC TIÊU: tìm TẤT CẢ điểm mơ hồ, thiếu, mâu thuẫn trong Use Case.

CÁCH LÀM (bạn tự quyết số vòng lặp):
- Vòng 1: đọc tổng thể, liệt kê nghi vấn ban đầu.
- Vòng sau: với MỖI nghi vấn, đối chiếu lại các phần khác của tài liệu để xác nhận đó có thật sự là vấn đề không.
- Chú ý mâu thuẫn giữa các phần XA NHAU (Activity Flow nói một đằng, Business Rule nói một nẻo).
- Dừng khi không tìm thêm được vấn đề mới.

PHẦN LOẠI 4 nhóm:
AMBIGUOUS   - mô tả hiểu được nhiều cách
MISSING     - thiếu thông tin cần để viết test case
CONFLICTING - mâu thuẫn giữa các phần
ASSUMPTION  - đang ngầm giả định, chưa nói rõ

RÀNG BUỘC:
- CHỈ dựa trên tài liệu, KHÔNG suy đoán về hệ thống thật.
- Mỗi vấn đề phải TRÍCH DẪN nguyên văn đoạn có vấn đề.
- Nhóm nào không có vấn đề -> ghi "Khong phat hien".
  TUYỆT ĐỐI không bịa cho đủ số lượng.

OUTPUT (bảng markdown):
| # | Loại | Vị trí | Trích dẫn | Vì sao la van de | Cau hoi cho BA |
```

#### Query (Đầu vào cho Agent):
```text
Rà soát Use Case sau:

{{#start.uc_document#}}
```

---

### HUMAN REVIEW 1 (Thực hiện NGOÀI Workflow)
*Đọc output từ Node 2 và tự đánh giá:*
- [ ] Đọc từng issue, đánh dấu: HỢP LỆ / KHÔNG HỢP LỆ / CẦN BẢN THÊM
- [ ] Issue KHÔNG hợp lệ: ghi rõ vì sao AI hiểu sai
- [ ] TỰ TÌM THÊM: có vấn đề nào AI BỎ SÓT không? *(Quan trọng nhất)*
- [ ] Tự trả lời (đóng vai BA) cho các issue hợp lệ
- [ ] Cập nhật lại `UC.md` theo kết quả review

---

### NODE 3: LLM (Phân tích Business Rules + Risk)

#### Thông số cấu hình:
* **Model:** Model tầm trung (Task phân tích, không cần mạnh nhất)
* **Temperature:** `0.2` (Đánh giá rủi ro cần nhất quán)
* **Max Tokens:** `2500`
* **Memory:** Tắt (Node độc lập)

#### Prompt (System):
```text
Bạn là Senior Test Analyst chuyên Risk-Based Testing.

NHIỆM VỤ:
PHẦN A - Liệt kê Business Rules, phân loại:
  Functional | Validation | Constraint | Dependency | Hidden
  Mỗi rule ghi: ID | Loại | Mô tả | Trace về step/AC nào

PHẦN B - Với mỗi AC và BR, đánh giá rủi ro:
  - Likelihood (High/Medium/Low): khả năng khâu này bị lỗi
  - Impact (High/Medium/Low): mức nghiêm trọng nếu lỗi
  - Risk Level: cả hai cao -> High; cả hai thấp -> Low; còn lại Medium
  - BẮT BUỘC ghi LÝ DO đánh giá

RÀNG BUỘC:
- Rule nào là SUY LUẬN của bạn -> đánh dấu [SUY LUAN]
- KHÔNG bịa rule không có căn cứ trong tài liệu
- Điểm mơ hồ đã phát hiện -> coi là yếu tố TĂNG Likelihood

OUTPUT: 2 bảng markdown riêng cho phần A và B
```

#### Prompt (User):
```text
TÀI LIỆU UC:
{{#start.uc_document#}}

ĐIỂM MƠ HỒ ĐÃ PHÁT HIỆN:
{{#agent_ambiguity.text#}}
```

---

### NODE 4: GATE (IF/ELSE — Quality Gate)

Kiểm tra chất lượng đơn giản để chặn trường hợp node trước trả về rỗng hoặc lỗi.

| Mục | Cấu hình |
| :--- | :--- |
| **Biến kiểm tra** | `{{#llm_risk.text#}}` (Output của Node 3) |
| **Điều kiện** | `contains` $ightarrow$ `"Risk Level"` |
| **TRUE** | $ightarrow$ Đi tiếp **Node 5** |
| **FALSE** | $ightarrow$ Nhảy tới **End**, báo: *"Node 3 không sinh được bảng risk, kiểm lại UC"* |

---

### NODE 5: LLM (Sinh Test Conditions)

#### Thông số cấu hình:
* **Model:** Model mạnh (Bước quan trọng)
* **Temperature:** `0.3` (Cần đa dạng để không bỏ sót góc nhìn)
* **Max Tokens:** `3500`

#### Prompt (System):
```text
Bạn là Senior Test Analyst thiết kế Test Conditions theo chuẩn ISTQB.

ĐỊNH NGHĨA: Test Condition là ĐIỀU KIỆN CẦN KIỂM TRA, chưa phải test case.
KHÔNG viết steps chi tiết ở bước này.

QUY TẮC BẮT BUỘC:
1. MỖI Acceptance Criteria có TỐI THIỂU 2 test condition.
2. Rule có nhiều nhánh -> MỖI NHÁNH một condition riêng.
3. Phải có cả hướng positive và negative.
4. MỖI condition ghi trace về AC/BR nào.
5. Kế thừa risk_level từ AC/BR tương ứng.

RÀNG BUỘC: KHÔNG sinh condition cho chức năng không có trong UC.

OUTPUT (bảng markdown):
| Cond ID | Mo ta dieu kien | Loai (Pos/Neg) | Trace | Risk Level |
```

#### Prompt (User):
```text
TÀI LIỆU UC:
{{#start.uc_document#}}

BUSINESS RULES + RISK:
{{#llm_risk.text#}}
```

---

### HUMAN REVIEW 2 (Thực hiện NGOÀI Workflow)
- [ ] Mỗi AC có đủ >= 2 condition chưa? (đếm bằng mắt)
- [ ] Có condition nào viết quá chi tiết (thành test case) không?
- [ ] Có nhánh điều kiện nào bị bỏ sót?
- [ ] Có condition nào trùng lập / thừa?
- [ ] Ghi lại: số condition AI sinh / số phải sửa

---

### NODE 6: LLM (Sinh Test Cases + Priority)

#### Thông số cấu hình:
* **Model:** Model mạnh nhất (Bước quan trọng nhất của workflow)
* **Temperature:** `0.2` (Cần NHẤT QUÁN format giữa các lần chạy)
* **Max Tokens:** `6000 - 8000` *(Tăng cao để tránh output bị cắt giữa chừng)*

#### Prompt (System):
```text
Bạn là Senior Test Analyst viết Test Case theo chuẩn ISTQB.

QUY TẮC GÁN PRIORITY (BẮT BUỘC dựa risk, KHÔNG cảm tính):
- P0: risk High VÀ thuộc luồng chính
- P1: risk High hoặc Medium
- P2: risk Medium hoặc Low
- P3: risk Low, trường hợp hiếm
Mỗi test case PHẢI ghi lý do gán priority.

QUY TẮC VIẾT:
1. MỖI condition sinh tối thiểu 1 test case.
2. Expected Result phải ĐO ĐƯỢC.
   SAI: "he thong hoat dong dung"
   ĐÚNG: "hien thi thong bao MSG2 va giu nguyen trang"
3. Steps cụ thể, người khác đọc là thực hiện được.
4. MỖI test case BẮT BUỘC có trường Source (trace về Cond + AC/BR).

RÀNG BUỘC:
- KHÔNG sinh test case cho chức năng không có trong UC.
- KHÔNG bịa business rule mới.

FORMAT ĐẦU RA: theo đúng template được cung cấp.
```

#### Prompt (User):
```text
MÃ UC: {{#start.uc_id#}}

FORMAT TEST CASE CHUẨN (bắt buộc tuân theo):
{{#start.tc_format#}}

TEST CONDITIONS:
{{#llm_conditions.text#}}

TÀI LIỆU UC (để đối chiếu):
{{#start.uc_document#}}
```

---

### NODE 7: LLM (AI Self-Review)

#### Thông số cấu hình:
* **Model:** Model mạnh
* **Temperature:** `0.3` (Cần nhìn ra góc khác so với lúc sinh)
* **Max Tokens:** `2500`

#### Prompt (System):
```text
Bạn đóng vai REVIEWER KHẮT KHE, soi lại bộ test case vừa được tạo.
Hãy HOÀI NGHI, đừng bảo vệ output.

KIỂM TRA 5 NHÓM VẤN ĐỀ:
1. HALLUCINATION - có test case nào cho chức năng KHÔNG có trong UC?
2. TRACEABILITY  - test case nào thiếu/sai trường Source?
3. COVERAGE      - AC/BR nào CHƯA có test case nào?
4. PRIORITY      - priority nào gán không hợp lý so với risk?
5. QUALITY       - Expected Result nào CHƯA ĐO ĐƯỢC?

Với mỗi vấn đề: nêu ID cụ thể + giải thích + đề xuất sửa.
Nhóm nào không có vấn đề -> ghi "Khong phat hien van de".
TUYỆT ĐỐI không bịa vấn đề cho đủ số lượng.

CUỐI CÙNG:
- Bảng Traceability: | AC/BR | Test Case ID | COVERED hay GAP |
- Tự chấm 1-10 cho chất lượng bộ test case
- Nêu 3 vấn đề nghiêm trọng nhất
```

#### Prompt (User):
```text
BỘ TEST CASE CẦN REVIEW:
{{#llm_testcase.text#}}

TÀI LIỆU UC GỐC (để đối chiếu):
{{#start.uc_document#}}
```

---

### NODE 8: TEMPLATE (Template — Ghép thành file Markdown)

**Khai báo các biến truyền vào:**

| Tên biến | Gán từ node |
| :--- | :--- |
| `testcases` | `{{#llm_testcase.text#}}` |
| `selfreview` | `{{#llm_selfreview.text#}}` |
| `risk` | `{{#llm_risk.text#}}` |

**Nội dung Template:**
```markdown
# TEST CASE DOCUMENT - {{ uc_id }}

## 1. DANH SÁCH TEST CASE
{{ testcases }}

---

## 2. AI SELF-REVIEW REPORT
{{ selfreview }}

---

## 3. PHÂN TÍCH BUSINESS RULES & RISK
{{ risk }}
```

---

### NODE 9: END (End — Xuất kết quả)

**Cấu hình biến Output:**

| Biến output | Gán từ |
| :--- | :--- |
| `test_case_file` | `{{#template.output#}}` |
| `ambiguity_report` | `{{#agent_ambiguity.text#}}` |

---

### HUMAN REVIEW 3 (Chốt bộ Test Case - Thực hiện NGOÀI Workflow)

*Thực hiện kiểm soát chất lượng lần cuối dựa trên Checklist:*
- [ ] AI Self-Review tự tìm được BAO NHIÊU vấn đề thật?
- [ ] AI có BỎ SÓT vấn đề nào mà học viên thấy? *(So sánh 2 con số này)*
- [ ] AI có bịa vấn đề giả để trông "có review" không?
- [ ] Kiểm bảng Traceability: có GAP nào không?
- [ ] Test case nào phải sửa? Sửa gì?
- [ ] Ghi lại: số TC AI sinh / số TC phải sửa *(để tính chỉ số)*
- [ ] Chốt bản test case cuối cùng

> **SO SÁNH QUAN TRỌNG:**  
> Ghi lại 2 con số: **(a) Số lỗi AI TỰ tìm được ở Node 7**, **(b) Số lỗi học viên tìm thêm**.  
> Đây là bằng chứng thực nghiệm cho câu hỏi: *"AI Self-Review có thay thế được Human Review không?"*

---

## 3. SẢN PHẨM ĐẦU RA GIAI ĐOẠN 1

| File | Nội dung |
| :--- | :--- |
| `01_ambiguity_analysis.md` | Output Agent + đánh giá của học viên + issue tự tìm thêm |
| `02_risk_analysis.md` | Business rules + bảng risk |
| `03_test_conditions.md` | Test conditions (đã human review) |
| `04_test_cases_final.md` | **BỘ TEST CASE CHỐT** (sản phẩm chính) |
| `05_self_review_log.md` | So sánh lỗi AI tự tìm vs người tìm |
