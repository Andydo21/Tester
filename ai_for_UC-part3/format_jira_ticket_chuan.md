# FORMAT JIRA TICKET

> **Dùng cho:** Khóa AI for Tester — Mock Project (Giai đoạn 2)
> **Mục đích:** Upload vào AI Agent làm knowledge để agent sinh nội dung ticket đúng chuẩn

---

## Phân biệt với Bug Report

Đây là 2 tài liệu **khác mục đích**, không phải bản dài/bản ngắn của nhau:

| | **Bug Report** | **Jira Ticket** |
|---|---|---|
| **Dành cho** | Lưu hồ sơ QA, audit | **Dev xử lý ngay** |
| **Trọng tâm** | Đầy đủ evidence, root cause có verify | Đủ để dev tái hiện và fix |
| **Độ dài** | Chi tiết | **Ngắn gọn, actionable** |
| **Root cause** | Bắt buộc, kèm số liệu | Tùy chọn — nếu có thì tóm tắt |

> **Nguyên tắc:** Jira ticket là **phiếu giao việc**, không phải báo cáo.
> Dev mở lên phải biết ngay: lỗi gì, tái hiện sao, sửa ở đâu.

---

## PHẦN A — CÁC TRƯỜNG CỦA TICKET

### A1. Trường bắt buộc

| Trường Jira | Quy ước điền | Ai quyết |
|---|---|---|
| **Summary** | `[Component] Hiện tượng khi điều kiện` — tối đa ~80 ký tự | AI |
| **Issue Type** | `Bug` | AI |
| **Project / Component** | Module bị lỗi | AI |
| **Affects Version/s** | Build phát hiện lỗi | Người |
| **Environment** | Env · Build · Browser/OS · config đặc biệt | AI |
| **Description** | Theo cấu trúc ở mục A3 | AI |
| **Severity** | Blocker / Critical / Major / Minor / Trivial | AI đề xuất → **Người chốt** |
| **Priority** | P0 / P1 / P2 / P3 | AI đề xuất → **Người chốt** |

### A2. Trường nên có

| Trường | Nội dung |
|---|---|
| **Labels** | `regression`, `payment`, `integration`, `needs-info`... |
| **Linked issues** | `relates to` / `duplicates` / `blocks` + bug liên quan |
| **Attachments** | Log, screenshot, video, file request/response |
| **Sprint / Fix Version** | Người điền theo kế hoạch |
| **Assignee** | Để trống — team lead phân công |

---

### A3. Cấu trúc phần Description

```
h3. Mô tả
<1-2 câu: hiện tượng gì, ảnh hưởng ai>

h3. Steps to Reproduce
# ...
# ...
# ...

*Repro Rate:* X/Y

h3. Expected
<kết quả mong đợi — trích AC/BR nào>

h3. Actual
<kết quả thực tế>

h3. Evidence
{code}
<đoạn log liên quan>
{code}
<liệt kê file đính kèm>

h3. Root Cause (nếu đã verify)
<tóm tắt 1-2 câu + số liệu verify>
<chưa verify thì ghi: [CHUA VERIFY] hoặc bỏ mục này>

h3. Trace
* Test Case: TC_UCxxx_yyy
* Requirement: ACx / BRx
```

> **Lưu ý:** Cú pháp `h3.`, `#`, `{code}` là markup của Jira.
> Nếu team dùng editor mới, đổi sang định dạng tương ứng.

---

### Ví dụ

| SAI | ĐÚNG |
|---|---|
| Lỗi thanh toán | `[Checkout] Đơn hàng không được tạo sau khi thanh toán thành công` |
| Không đăng nhập được | `[Login] Không đăng nhập được khi mật khẩu chứa ký tự đặc biệt` |
| Bug ở trang chủ | `[Homepage] Banner khuyến mãi hiển thị sai giá trên mobile` |

### Quy tắc

- **Không** dùng từ mơ hồ: "lỗi", "không chạy", "có vấn đề"
- **Không** viết hoa toàn bộ
- **Có** nêu điều kiện nếu lỗi chỉ xảy ra trong tình huống nhất định
- **Có** ghi rõ nền tảng nếu lỗi đặc thù (mobile/browser cụ thể)

---

## PHẦN C — VÍ DỤ TICKET HOÀN CHỈNH

```
Summary        : [Checkout] Đơn hàng không được tạo sau khi thanh toán thành công
Issue Type     : Bug
Component      : Checkout / Payment
Affects Version: booking-api v4.2.0
Severity       : Critical
Priority       : P0
Labels         : payment, integration, data-loss
Linked issues  : relates to BUG-CHECKOUT-009
Environment    : Staging | booking-web v4.2.1 / booking-api v4.2.0
                 Chrome 128 | webhook timeout = 30s | chưa có idempotency

--- DESCRIPTION ---

h3. Mô tả
Khách hàng thanh toán thành công (đã bị trừ tiền) nhưng đơn hàng
không được tạo trong hệ thống. Ảnh hưởng trực tiếp đến doanh thu
và trải nghiệm khách hàng.

h3. Steps to Reproduce
# Đăng nhập, chọn phòng RM-501, bấm "Đặt phòng"
# Chuyển sang cổng thanh toán, nhập thẻ test, xác nhận
# Cổng thanh toán báo "Thanh toán thành công"
# Quay lại app, vào "Lịch sử đặt phòng"

*Repro Rate:* 2/10 (tăng lên 6/10 khi hệ thống tải cao)

h3. Expected
Đơn hàng xuất hiện trong lịch sử với trạng thái CONFIRMED (theo AC5)

h3. Actual
Không có đơn hàng nào được tạo, trong khi tiền đã bị trừ

h3. Evidence
{code}
[14:22:41.203] POST /api/payment/webhook
[14:23:11.207] ERROR WebhookHandler: request timeout after 30000ms
[14:23:11.210] WARN  No retry configured for webhook processing
[14:23:11.215] ERROR OrderService: createOrder aborted, rolled back
{code}

DB state:
* payment_transactions : Có bản ghi TXN-99217 (SUCCESS)
* orders               : KHÔNG có bản ghi
* order_temp           : Có TMP-88421, kẹt ở PENDING

Attachments: payment_log.txt, db_state.png

h3. Root Cause (đã verify)
Webhook handler timeout sau 30s trong khi cổng thanh toán phản hồi
chậm hơn ngưỡng này lúc tải cao → transaction bị rollback.
Verify: tăng timeout lên 90s → 0/20 lần fail (trước đó 6/20).

[CHUA VERIFY] Nghi ngờ cổng thanh toán không gửi đủ 3 lần retry
như cam kết — cần log từ nhà cung cấp.

h3. Trace
* Test Case: TC_UC012_007
* Requirement: AC5
```

---

## PHẦN D — QUY TẮC CHO AI AGENT

> Phần này **giữ nguyên khi upload** để agent tuân thủ.

1. **KHÔNG tự tạo ticket trên Jira.** Chỉ sinh **nội dung** để người duyệt rồi copy lên.

2. **Chỉ dùng thông tin được cung cấp.** Không bịa log, không bịa bước tái hiện.
   Trường nào thiếu dữ liệu — ghi `N/A - cần bổ sung`, tuyệt đối không tự điền.

3. **Severity và Priority là 2 chiều khác nhau:**
   - Severity = tác động **kỹ thuật**
   - Priority = mức khẩn cấp **kinh doanh**

   → AI chỉ **đề xuất**, ghi rõ `(đề xuất - chờ người chốt)`.

4. **Root Cause chỉ ghi cái đã verify**, kèm số liệu.
   Chưa verify → đánh dấu `[CHUA VERIFY]` hoặc **bỏ hẳn mục này**.

5. **Repro Rate bắt buộc là số `X/Y`.** Không dùng "thỉnh thoảng", "hay bị".

6. **Expected phải trích nguồn** AC/BR nào, không viết "hệ thống hoạt động đúng".

7. **Summary theo công thức** `[Component] Hiện tượng khi điều kiện`, tối đa ~80 ký tự.

8. **Luôn có mục Trace** — Test Case ID và Requirement bị vi phạm.

9. **Không đề xuất Assignee.** Việc phân công thuộc về team lead.

10. **Giữ ticket NGẮN GỌN.** Đây là phiếu giao việc, không phải báo cáo đầy đủ —
    chi tiết dài đã có trong Bug Report.

---

## PHẦN E — CHECKLIST TRƯỚC KHI TẠO TICKET

```
[ ] Summary đọc là hiểu ngay, có [Component] đầu dòng?
[ ] Steps đủ để tự tái hiện, không cần hỏi lại?
[ ] Repro Rate ghi bằng số (X/Y)?
[ ] Expected có trích AC/BR?
[ ] Đã đính kèm log/screenshot?
[ ] Severity và Priority điền RIÊNG, không gộp?
[ ] Root cause chưa verify đã đánh dấu [CHUA VERIFY]?
[ ] Có Test Case ID và Requirement trong mục Trace?
[ ] Đã masking dữ liệu nhạy cảm (email, token, số thẻ)?
[ ] Đã kiểm trùng với ticket đã có chưa?
```

---

## PHẦN F — LỖI THƯỜNG GẶP

| Lỗi | Sai | Đúng |
|---|---|---|
| Summary mơ hồ | "Lỗi thanh toán" | `[Checkout] Đơn hàng không được tạo sau khi thanh toán thành công` |
| Thiếu Component | "Không đăng nhập được" | `[Login] Không đăng nhập được khi mật khẩu chứa ký tự đặc biệt` |
| Repro rate định tính | "Thỉnh thoảng bị" | "2/10 lần" |
| Expected chung chung | "Hệ thống hoạt động đúng" | "Đơn chuyển trạng thái CONFIRMED (AC5)" |
| Gộp Severity/Priority | Chỉ ghi "Critical" | Severity: `Critical` · Priority: P0 |
| Root cause chưa verify | Khẳng định chắc chắn | Ghi rõ `[CHUA VERIFY]` |
| Ticket dài như báo cáo | Copy nguyên Bug Report | Tóm gọn, chi tiết để ở Bug Report |
| Không trace | Bỏ trống | Test Case: TC_UC012_007 / AC5 |

---

## Danh sách tài liệu upload cho Agent

Sau khi có file này, knowledge của Agent Giai đoạn 2 đã đủ:

| # | Tài liệu | Nguồn |
|---|---|---|
| 1 | UC đã anonymize | Học viên tự làm (Bước 0) |
| 2 | Bộ Test Case | Học viên tự làm (Giai đoạn 1) |
| 3 | Format Bug Report | GV cấp |
| 4 | **Format Jira Ticket** | **File này** |
| 5 | Quy ước Severity/Priority | Nằm trong Format Bug Report |
| 6 | Bảng Risk | Học viên tự làm (Giai đoạn 1) |

---

*Tài liệu dùng chung cho toàn khóa. Khi upload vào AI Agent, giữ nguyên
cả Phần D (quy tắc cho AI) để agent tuân thủ.*
