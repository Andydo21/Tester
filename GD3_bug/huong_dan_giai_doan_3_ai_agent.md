# HƯỚNG DẪN CHI TIẾT: GIAI ĐOẠN 3 — AI AGENT PHÂN TÍCH BUG & LOG JIRA

* **Công cụ**: AI Agent trên nền tảng miễn phí (Claude Project / Custom GPT / Gemini Gem)
* **Sản phẩm đầu ra**: 6 tệp tài liệu phân tích lỗi từ `06_agent_config.md` đến `11_jira_ticket.md` và biên bản rà soát `HR4_human_review.md`.

---

## 1. VÌ SAO DÙNG AGENT, KHÔNG DÙNG WORKFLOW?

| Đặc điểm điều tra bug | Vì sao phù hợp với Agent |
| :--- | :--- |
| **Không biết trước phải xem evidence nào** | Agent tự quyết định đọc log trước hay trạng thái cơ sở dữ liệu (DB state) trước dựa trên triệu chứng lỗi. |
| **Số giả thuyết thay đổi theo từng bug** | Với bug đơn giản chỉ cần 3 giả thuyết, bug phức tạp cần tới 8 giả thuyết — số lượng không cố định. |
| **Cần tra đi tra lại nhiều vòng** | Agent tự lặp lại quá trình đặt câu hỏi và phân tích cho đến khi thu thập đủ căn cứ. |
| **Mỗi bug một hướng điều tra khác nhau** | Luồng làm việc (Workflow) cố định sẽ bị "đơ" hoặc quá cứng nhắc khi gặp các lỗi lạ/phức tạp. |

> **Ví dụ kinh điển của Agent**:
> "Điều tra bug này" $\rightarrow$ Agent tự động đọc mô tả, xem file log, soi trạng thái DB, đối chiếu test case, đề xuất giả thuyết, tự tra cứu lại. Số bước thực hiện hoàn toàn không biết trước.

---

## 2. KIẾN THỨC CẦN "TRAINING" CHO AGENT

> **LÀM RÕ KHÁI NIỆM "TRAINING":**
> Training ở đây **KHÔNG** phải là fine-tuning (huấn luyện lại trọng số mô hình). Đây là quá trình **NẠP KIẾN THỨC (Knowledge)** và **ĐẶT CHỈ DẪN (Instruction)** cho Agent — mô hình nền tảng giữ nguyên, chỉ bổ sung tài liệu tham chiếu ngữ cảnh.

### 2.1 Tài liệu cần UPLOAD vào Agent (Knowledge)

| # | Tài liệu | Nội dung chi tiết | Mức độ bắt buộc |
| :-: | :--- | :--- | :---: |
| 1 | **UC đã làm sạch** | Tệp `UC08_clean.md` từ Bước 0 để Agent hiểu rõ các yêu cầu nghiệp vụ của chức năng đang test. | **BẮT BUỘC** |
| 2 | **Bộ Test Case** | Tệp test case từ Giai đoạn 1 (`04_test_cases_final.md`) để trace xem lỗi phát hiện từ kịch bản nào. | **BẮT BUỘC** |
| 3 | **Format Bug Report chuẩn** | Mẫu Bug Report chuẩn của dự án (`format_bug_report_chuan.md`). | **BẮT BUỘC** |
| 4 | **Format Jira Ticket** | Mẫu Jira Ticket với các trường bắt buộc của dự án (`format_jira_ticket_chuan.md`). | **BẮT BUỘC** |
| 5 | Quy ước Severity/Priority | Bảng định nghĩa thế nào là lỗi Critical, Major, Minor trong dự án. | Nên có |
| 6 | Bảng risk từ Giai đoạn 1 | Để Agent hiểu chức năng nào có rủi ro cao để tập trung điều tra. | Nên có |
| 7 | Bug mẫu đã viết tốt | 2 - 3 báo cáo lỗi mẫu chuẩn để Agent học cách viết lời văn kỹ thuật. | Nên có |

### 2.2 Kiến thức đặt trong INSTRUCTION (Dán trực tiếp vào ô cấu hình)

Những kiến thức về phương pháp luận cần được viết thẳng vào Instruction của Agent để định hình tư duy:

* **Phân biệt Symptom (Triệu chứng) vs Root Cause (Nguyên nhân gốc rễ)**: 
  * *"API trả về lỗi 500"* chỉ là **TRIỆU CHỨNG**, không phải là nguyên nhân gốc rễ. Agent phải đào sâu tìm ra lý do thực tế (ví dụ: tràn bộ nhớ do đính kèm file vượt dung lượng, hoặc thiếu trường dữ liệu trong câu lệnh SQL).
* **Tư duy giả thuyết (Hypothesis Thinking)**:
  * Agent chỉ được đưa ra các giả thuyết (HYPOTHESIS), tuyệt đối không được kết luận nguyên nhân gốc rễ khi chưa có kết quả thực nghiệm kiểm chứng (Verify).
* **Falsification (Nguyên lý bác bỏ)**:
  * Mỗi giả thuyết đề xuất **BẮT BUỘC** phải có cả bằng chứng ủng hộ (Evidence ủng hộ) và bằng chứng loại trừ (Evidence loại trừ) để tránh lỗi thiên kiến xác nhận (confirmation bias).
* **Quy ước xác suất**:
  * **High (>60%)**: Có ít nhất 2 bằng chứng trực tiếp ủng hộ.
  * **Medium**: Có 1 bằng chứng trực tiếp ủng hộ.
  * **Low**: Chỉ dựa trên suy luận logic, chưa có bằng chứng trực tiếp.
* **Thí nghiệm kiểm chứng (Verify)**:
  * Mỗi giả thuyết phải đi kèm cách kiểm chứng đo lường được (chạy thử nghiệm bao nhiêu lần, kết quả mong đợi thế nào).
* **Ranh giới quyền hạn**:
  * Agent **KHÔNG** được tự động tạo ticket thật trên hệ thống quản lý qua API/MCP khi chưa có sự duyệt qua của con người. Agent chỉ chịu trách nhiệm sinh nội dung để người dùng sao chép bằng tay.

---

## 3. CẤU HÌNH CHI TIẾT AGENT

### 3.1 Thông số cơ bản
* **Nền tảng**: Claude Project / Custom GPT / Gemini Gem (ghi rõ nền tảng lựa chọn vào báo cáo).
* **Model**: Model mạnh nhất có sẵn (ví dụ: Claude 3.5 Sonnet, GPT-4o, Gemini 1.5 Pro) để đảm bảo khả năng lập luận và điều tra lỗi tốt.
* **Temperature**: `0.3 - 0.4` (đủ linh hoạt để nghĩ ra nhiều giả thuyết nhưng không quá sáng tạo làm trôi thông tin).
* **Knowledge**: Tải lên 4 - 7 tệp tài liệu tham khảo ở mục 2.1.
* **Tools**: Theo cấu hình mục 3.2.

### 3.2 Cấu hình Tools (Nếu nền tảng hỗ trợ)
* **Đọc file / Knowledge retrieval**: **CÓ** (Bắt buộc để tra cứu tài liệu UC và Test Case đã upload).
* **Phân tích dữ liệu / Code interpreter**: **CÓ** (Hữu ích khi cần đếm, thống kê hoặc xử lý file log lớn).
* **Tìm kiếm web (Web search)**: **KHÔNG** (Tránh việc Agent tra cứu giải pháp chung chung trên mạng dẫn tới suy đoán sai lệch bối cảnh nội bộ dự án).
* **Tạo ticket Jira thật (qua API/MCP)**: **KHÔNG** (Tránh việc Agent log trực tiếp lỗi chưa được verify lên hệ thống thật của khách hàng).

---

## 4. QUY TRÌNH THỰC HIỆN GIAI ĐOẠN 3 (STEP-BY-STEP)

```mermaid
graph TD
    A[B3.1: Cung cấp Input cho Agent <br> Mô tả + Log + Screenshot] --> B[B3.2: Agent phân tích <br> Dựng timeline + Phân loại bug]
    B --> C[B3.3: Agent đưa Giả thuyết <br> Bảng 5 giả thuyết đầy đủ 6 cột]
    C --> D[B3.4: HUMAN VERIFY <br> Chạy thực nghiệm trên hệ thống thật]
    D --> E[B3.5: Agent sinh tài liệu hoàn chỉnh <br> Bug Report & Jira Ticket]
    E --> F[B3.6: HUMAN REVIEW 4 <br> Rà soát lỗi, Severity & Steps]
```

### BƯỚC 3.1: Cung cấp đầu vào (Input) cho Agent
Người dùng cung cấp bối cảnh lỗi tìm được ở GĐ2 thông qua giao diện chat:
* **Bug description**: Mô tả sơ bộ lỗi phát hiện được.
* **Steps to reproduce**: Các bước thao tác thủ công đã làm xuất hiện lỗi.
* **Log**: Trích đoạn nhật ký hệ thống (Console log, Network log, API response, Server log).
* **DB/State**: Trạng thái dữ liệu trong database trước và sau khi lỗi xảy ra.
* **Environment**: Build version, OS, trình duyệt thử nghiệm.
* **Context bổ sung**: Thời gian cao điểm sập mạng, lỗi xảy ra ngẫu nhiên hay liên tục...

### BƯỚC 3.2: Agent phân tích lỗi (Giai đoạn A)
* **Lệnh gửi Agent (Prompt)**:
  ```text
  Phân tích bug sau. Chỉ làm GIAI ĐOẠN A (Phân tích hiện tượng), chưa đưa ra giả thuyết nguyên nhân gốc rễ.
  [Dán nội dung mô tả lỗi + bằng chứng logs/screenshots ở bước 3.1 vào đây]
  ```
* **Kết quả mong đợi từ Agent**:
  * Timeline sự kiện dựng lại chi tiết từ log.
  * Phân loại lỗi (Category: Functional/UI/Security, Layer: FE/BE/DB/Infra).
  * Phân tích mức độ ảnh hưởng (Impact Analysis).
  * Truy vết ngược (Traceability) lỗi này được phát hiện từ Test Case ID nào ở Giai đoạn 1.
  * Danh sách bằng chứng (Evidence) còn thiếu cần người dùng bổ sung.

### BƯỚC 3.3: Agent đưa ra giả thuyết (Giai đoạn B)
* **Lệnh gửi Agent (Prompt)**:
  ```text
  Giờ hãy đưa ra tối thiểu 5 giả thuyết về nguyên nhân gốc rễ (Root Cause Hypotheses) của lỗi này. Trình bày dưới dạng bảng có đầy đủ 6 cột theo quy định.
  ```
* **Yêu cầu bảng giả thuyết (Bắt buộc đủ 6 cột)**:

| Rank | Hypothesis (Giả thuyết) | Xác suất & Lý do | Evidence ỦNG HỘ | Evidence LOẠI TRỪ | Cách verify (Đo lường được) |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | Giả thuyết 1 | High/Medium/Low kèm lý do biện luận | Các dòng log/sự kiện củng cố giả thuyết này | Các dòng log chứng minh giả thuyết này sai | Các bước thực nghiệm cụ thể (chạy bao nhiêu lần, lệnh gì) |

> **LƯU Ý QUAN TRỌNG**: Cột **Evidence LOẠI TRỪ** là bắt buộc. Nếu để trống nghĩa là Agent đang mắc lỗi thiên kiến xác nhận (chỉ đi tìm bằng chứng chứng minh mình đúng), kết quả phân tích sẽ không được công nhận là khoa học.

---

## 5. BƯỚC QUAN TRỌNG NHẤT: HUMAN VERIFY (Xác minh giả thuyết)

> **AI KHÔNG THỂ TỰ XÁC MINH GIẢ THUYẾT**. AI không thể truy cập trực tiếp vào hệ thống thật để chạy thực nghiệm. Bước này bắt buộc **100% do con người (Human Tester)** thực hiện.

Học viên tiến hành chạy thực nghiệm kiểm chứng cho **TOP 3 giả thuyết** có độ ưu tiên cao nhất từ bảng giả thuyết của Agent.

* **Yêu cầu ghi nhận số liệu cứng (X/Y)**: Không chấp nhận mô tả định tính chung chung kiểu *"vẫn còn lỗi"* hay *"hệ thống chạy mượt hơn"*. Kết quả phải được lượng hóa bằng số liệu chạy cụ thể, ví dụ: *"Lỗi xảy ra 15/20 lần thử nghiệm khi gửi payload trống"*.
* **Bảng kết quả kiểm chứng (Human Verify Table)**:

| Hypothesis | Thí nghiệm cụ thể | Số lần chạy | Kết quả (X/Y lần lỗi) | Kết luận |
| :--- | :--- | :---: | :---: | :--- |
| **H1** | Chạy PUT request với status mới trực tiếp qua Postman. | 20 lần | 20/20 lần thành công | **Confirmed** (Xác nhận là Root Cause) |
| **H2** | Nhập ký tự chữ vào trường Phone number trên UI. | 20 lần | 0/20 lần lỗi (bị chặn trên UI) | **Rejected** (Bác bỏ giả thuyết) |

---

## 6. AGENT XUẤT BÁO CÁO HOÀN CHỈNH & JIRA TICKET

Sau khi người dùng gửi kết quả thực nghiệm kiểm chứng, Agent sẽ đóng gói tài liệu.

* **Lệnh gửi Agent (Prompt)**:
  ```text
  Tôi đã hoàn thành xác minh thực nghiệm. Kết quả như sau:
  - H1: [Confirmed/Rejected] - Số liệu thực tế: X/Y lần.
  - H2: [Confirmed/Rejected] - Số liệu thực tế: X/Y lần.
  - H3: [Confirmed/Rejected] - Số liệu thực tế: X/Y lần.

  Nguyên nhân gốc rễ đã được xác nhận: [Ghi rõ nguyên nhân tìm được].

  Giờ hãy xuất cho tôi:
  A. Báo cáo lỗi (Bug Report) hoàn chỉnh theo định dạng mẫu đã upload.
  B. Nội dung chi tiết của vé lỗi Jira (Jira Ticket) theo định dạng mẫu đã upload.
  ```

### Các trường bắt buộc phải có trong Jira Ticket:
1. **Summary**: Tiêu đề ngắn gọn, mô tả chính xác triệu chứng chính. (AI đề xuất)
2. **Issue Type**: Mặc định là `Bug`. (AI chọn)
3. **Priority**: Mức độ ưu tiên xử lý (P0 - P3). (AI đề xuất $\rightarrow$ **Người dùng chốt**)
4. **Severity**: Mức độ nghiêm trọng kỹ thuật (Blocker/Critical/Major/Minor). (AI đề xuất $\rightarrow$ **Người dùng chốt**)
5. **Component**: Module/Chức năng bị ảnh hưởng trong hệ thống. (AI chọn)
6. **Affects Version**: Phiên bản phát hiện lỗi. (Người dùng điền)
7. **Description**: Mô tả lỗi và tác động nghiệp vụ (Impact). (AI viết)
8. **Steps to Reproduce**: Các bước tái hiện lỗi chi tiết kèm tỉ lệ tái hiện thực tế. (AI viết)
9. **Expected / Actual**: Kết quả mong đợi đối chiếu với kết quả thực tế. (AI viết)
10. **Environment**: Hệ điều hành, trình duyệt, môi trường (Staging/UAT). (AI viết)
11. **Root Cause**: Ghi rõ nguyên nhân gốc rễ đã được kiểm chứng bằng thực nghiệm (kèm số liệu thực tế X/Y). Những gì chưa được kiểm chứng bắt buộc phải đánh dấu nhãn `[CHƯA VERIFY]`.
12. **Linked Test Case**: Mã Test Case ID phát hiện ra bug (truy vết từ GĐ1). (AI trace)
13. **Attachments**: File đính kèm (Screenshots bằng chứng, log files). (Người dùng đính kèm)

---

## 7. QUY TRÌNH HẬU AGENT: HUMAN REVIEW (HR4)

Học viên bắt buộc phải tự lập tài liệu **`HR4_human_review.md`** để tự đối soát và kiểm duyệt nội dung trước khi log lỗi lên Jira:

* [ ] **Đối soát log**: Agent có tự ý bịa thêm bất kỳ dòng log nào không? (Đối chiếu từng dòng trích dẫn của Agent với file log gốc).
* [ ] **Triệu chứng vs Nguyên nhân**: Agent có nhầm lẫn triệu chứng bề ngoài thành nguyên nhân gốc rễ không?
* [ ] **Số liệu thực nghiệm**: Mục Root Cause trong Jira Ticket đã ghi kèm số liệu thực tế (X/Y) đã verify chưa?
* [ ] **Trạng thái chưa kiểm chứng**: Các giả thuyết chưa verify có được đánh dấu nhãn `[CHƯA VERIFY]` rõ ràng không?
* [ ] **Mức độ Severity/Priority**: Mức độ nghiêm trọng đề xuất của Agent có hợp lý với thực tế vận hành kinh doanh của dự án hay không? (Ví dụ: Nâng lỗi bảo mật Bypass API status từ Major lên Critical).
* [ ] **Traceability**: Bug có trỏ về đúng mã Test Case ID phát hiện ra nó ở GĐ1 không?
* [ ] **Ghi nhận hiệu suất**: Ghi lại chỉ số: *Số trường thông tin Agent tự điền đúng* / *Số trường thông tin con người phải chỉnh sửa lại*.
