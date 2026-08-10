# FORMAT BUG REPORT CHUẨN

> **Dùng cho:** Khóa AI for Tester - Mock Project (Giai đoạn 2)  
> **Mục đích:** Mẫu chuẩn để tester viết bug report và upload vào AI Agent làm knowledge.

---

## PHẦN A - TEMPLATE

### A1. Thông tin định danh

| Trường | Giá trị | Ghi chú |
|---|---|---|
| **Bug ID** | `BUG-<MODULE>-<số 3 chữ số>` | VD: `BUG-LOGIN-001` |
| **Title** | `<Hiện tượng> khi <điều kiện>` | Ngắn gọn, đọc là hiểu ngay |
| **Reported by** | `<Người phát hiện>` |  |
| **Report Date** | `dd/mm/yyyy` |  |
| **Status** | `New / Open / Fixed / Verified / Closed / Reopened` |  |

---

### A2. Phân loại

| Trường | Giá trị |
|---|---|
| **Severity** | `Blocker / Critical / Major / Minor / Trivial` |
| **Priority** | `P0 / P1 / P2 / P3` |
| **Bug Type** | `Functional / UI / Data / Integration / Performance / Security` |
| **Component** | `Module/màn hình bị lỗi` |
| **Affects Version** | `Build phát hiện lỗi` |

---

### A3. Môi trường

| Trường | Giá trị |
|---|---|
| **Environment** | `Dev / Staging / UAT / Production` |
| **Build version** |  |
| **OS / Device** |  |
| **Browser** |  |
| **Cấu hình liên quan** | `Timeout, config đặc biệt... (nếu có)` |
| **Test data dùng** | `Tài khoản/dữ liệu test (đã masking)` |

---

### A4. Mô tả lỗi

**Preconditions**

> Điều kiện cần có **TRƯỚC** khi thực hiện các bước.

**Steps to Reproduce**

```text
1. ...
2. ...
3. ...
```

**Repro Rate**

- `X/Y`  
- VD: `3/10`  
- Bắt buộc ghi số, không ghi "thỉnh thoảng".

**Expected Result**

> Kết quả mong đợi phải **đo được**, trích từ requirement/AC nào.

**Actual Result**

> Kết quả thực tế quan sát được.

---

### A5. Evidence

| Loại | Nội dung |
|---|---|
| **Screenshot / Video** | Đính kèm file |
| **Log / Stack trace** | Dán đoạn log liên quan |
| **Request / Response** | Nếu là lỗi API |
| **DB / State** | Trạng thái dữ liệu sau khi lỗi |
| **Evidence còn thiếu** | Ghi rõ cái gì chưa thu thập được |

---

### A6. Root Cause

> ⚠️ **QUY TẮC BẮT BUỘC:** Mục này **CHỈ** ghi nguyên nhân đã được **VERIFY** bằng thực nghiệm, kèm số liệu.  
> Nguyên nhân chưa kiểm chứng phải đánh dấu **`[CHƯA VERIFY]`**.

| Trường | Nội dung |
|---|---|
| **Root cause đã verify** | Mô tả nguyên nhân gốc |
| **Cách verify** | Thí nghiệm đã chạy |
| **Số liệu verify** | `X/Y` (VD: sau khi sửa, 0/20 lần fail) |
| **Giả thuyết bị loại trừ** | Các hướng đã kiểm tra và loại |

---

### A7. Trace (truy vết)

| Trường | Giá trị |
|---|---|
| **Test Case ID** | TC nào phát hiện ra bug này |
| **Requirement / AC** | Vi phạm AC/BR nào |
| **Related bugs** | Bug liên quan (nếu có) |

---

### A8. Suggested Fix

> Hướng sửa đề xuất - ghi rõ đây là **đề xuất từ QA**, quyết định cuối thuộc về Dev/Tech Lead.

---

## PHẦN B - ĐỊNH NGHĨA SEVERITY & PRIORITY

> ⚠️ **Severity ≠ Priority.** Đây là 2 chiều khác nhau, không được gộp.

### B1. Severity - mức nghiêm trọng KỸ THUẬT

| Mức | Định nghĩa | Ví dụ |
|---|---|---|
| **Blocker** | Hệ thống/chức năng không dùng được, **không có workaround** | Không đăng nhập được |
| **Critical** | Chức năng chính lỗi nặng, **mất hoặc sai dữ liệu** | Thanh toán trừ tiền nhưng không tạo đơn |
| **Major** | Chức năng lỗi rõ ràng nhưng **có workaround** | Nút Export lỗi, nhưng copy tay được |
| **Minor** | Lỗi nhỏ, ít ảnh hưởng nghiệp vụ | Sai định dạng ngày hiển thị |
| **Trivial** | Lỗi hình thức | Sai chính tả nhãn |

### B2. Priority - mức khẩn cấp KINH DOANH

| Mức | Định nghĩa |
|---|---|
| **P0** | Fix ngay, chặn release |
| **P1** | Fix trong sprint hiện tại |
| **P2** | Fix sprint kế tiếp |
| **P3** | Backlog, fix khi có thời gian |

### B3. Vì sao tách 2 chiều?

| Tình huống | Severity | Priority |
|---|---|---|
| Crash ở trang admin nội bộ, 2 người dùng | Critical | P2 |
| Sai chính tả trên trang chủ, khách hàng thấy | Minor | P0 |

- Severity do QA đánh giá (kỹ thuật).
- Priority do PO/PM quyết (kinh doanh).

---

## PHẦN C - VÍ DỤ HOÀN CHỈNH

```text
Bug ID      : BUG-CHECKOUT-003
Title       : Đơn hàng không được tạo sau khi thanh toán thành công
Reported by : User A
Report Date : 15/08/2026
Status      : Open

Severity    : Critical
Priority    : P0
Bug Type    : Integration
Component   : Checkout / Payment
Affects Ver : booking-api v4.2.0

Environment : Staging
Build       : booking-web v4.2.1 / booking-api v4.2.0
Browser     : Chrome 128
Config      : Webhook timeout = 30s; chưa có idempotency

Preconditions:
- Tài khoản test đã đăng nhập
- Phòng RM-501 còn trống

Steps to Reproduce:
1. Chọn phòng RM-501, bấm "Đặt phòng"
2. Chuyển sang cổng thanh toán, nhập thẻ test, xác nhận
3. Cổng thanh toán báo "Thanh toán thành công"
4. Quay lại app, vào "Lịch sử đặt phòng"

Repro Rate: 2/10 (tăng lên 6/10 khi hệ thống tải cao)

Expected Result:
- Đơn hàng xuất hiện trong lịch sử với trạng thái CONFIRMED (theo AC5)

Actual Result:
- Không có đơn hàng nào được tạo
- Tiền đã bị trừ ở cổng thanh toán
```

### EVIDENCE

```text
Log:
[14:22:41.203] POST /api/payment/webhook
[14:23:11.207] ERROR WebhookHandler: request timeout after 30000ms
[14:23:11.210] WARN  No retry configured for webhook processing
[14:23:11.215] ERROR OrderService: createOrder aborted, transaction rolled back

Gateway dashboard:
- Transaction TXN-99217 | Status: SUCCESS | Webhook ACK: NONE

DB State:
- payment_transactions : Có bản ghi TXN-99217 (SUCCESS)
- orders              : KHÔNG có bản ghi
- order_temp          : Có TMP-88421, kẹt ở PENDING

Evidence còn thiếu:
- Log phía cổng thanh toán về các lần retry
```

### ROOT CAUSE

- `[CHƯA VERIFY]` Nghi ngờ cổng thanh toán không gửi đủ 3 lần retry như cam kết - cần log từ phía nhà cung cấp.

```text
Root cause đã verify:
Webhook handler timeout sau 30s trong khi cổng thanh toán phản hồi chậm hơn ngưỡng này lúc tải cao. Transaction bị rollback nên đơn hàng không được tạo, nhưng giao dịch thanh toán đã thành công.

Cách verify:
Tăng webhook timeout từ 30s lên 90s trên môi trường staging, chạy lại kịch bản đặt phòng liên tục vào khung giờ tải cao.

Số liệu verify:
- Trước khi sửa : 6/20 lần fail
- Sau khi sửa   : 0/20 lần fail

Giả thuyết bị loại trừ:
- Lỗi do PR #2871 refactor OrderService (rollback PR, vẫn fail 5/20 lần)
- Lỗi do trình duyệt/phía client (tái hiện được qua gọi API trực tiếp -> loại)
```

### TRACE

| Trường | Giá trị |
|---|---|
| **Test Case ID** | `TC_UC012_007` |
| **Requirement / AC** | `AC5 (đơn chuyển CONFIRMED sau thanh toán)` |
| **Related bugs** | `BUG-CHECKOUT-009` (webhook không được xử lý lại) |

### SUGGESTED FIX (đề xuất từ QA)

1. Tăng webhook timeout, hoặc chuyển sang xử lý bất đồng bộ qua queue.
2. Bổ sung cơ chế retry cho webhook handler.
3. Triển khai idempotency key để tránh tạo đơn trùng khi retry.

---

## PHẦN D - QUY TẮC CHO AI AGENT

1. **Chỉ dùng evidence được cung cấp.** Không bịa log, không bịa số liệu.
2. **Root Cause chỉ ghi cái đã verify.** Nếu chưa verify thì phải gắn `[CHƯA VERIFY]`.
3. **Phân biệt symptom và root cause.** "API trả lỗi 500" là triệu chứng, không phải nguyên nhân gốc.
4. **Severity và Priority là 2 chiều khác nhau.** AI chỉ được đề xuất, người duyệt quyết định cuối cùng.
5. **Repro Rate bắt buộc là số `X/Y`.** Không dùng "thỉnh thoảng", "hay bị".
6. **Expected Result phải trích từ AC/BR.** Không viết chung chung.
7. **Trường nào không có dữ liệu** thì ghi `N/A - cần bổ sung`, không tự điền bừa.
8. **Không tự tạo ticket trên hệ thống thật.** Chỉ sinh nội dung để người duyệt copy lên.

---

## PHẦN E - CHECKLIST TRƯỚC KHI SUBMIT

### ĐỊNH DANH & PHÂN LOẠI

- [ ] Title rõ ràng, không mơ hồ?
- [ ] Severity đánh giá theo tác động kỹ thuật?
- [ ] Priority đánh giá theo mức khẩn cấp kinh doanh?

### TÁI HIỆN

- [ ] Steps đủ chi tiết để người khác làm theo được?
- [ ] Repro Rate ghi bằng số (`X/Y`)?
- [ ] Expected Result có trích nguồn AC/BR?

### EVIDENCE

- [ ] Có log/screenshot/DB state chưa?
- [ ] Evidence còn thiếu đã ghi nhận chưa?
- [ ] Đã masking dữ liệu nhạy cảm (email, token, số thẻ)?

### ROOT CAUSE

- [ ] Chỉ ghi nguyên nhân ĐÃ VERIFY?
- [ ] Có số liệu verify `X/Y`?
- [ ] Phần chưa verify đã đánh dấu `[CHƯA VERIFY]`?
- [ ] Không nhầm triệu chứng thành nguyên nhân?

### TRACE

- [ ] Có Test Case ID phát hiện ra bug?
- [ ] Có Requirement/AC bị vi phạm?

---

## PHẦN F - LỖI THƯỜNG GẶP

| Lỗi | Sai | Đúng |
|---|---|---|
| Title mơ hồ | `Lỗi thanh toán` | `Đơn hàng không được tạo sau khi thanh toán thành công` |
| Repro rate định tính | `Thỉnh thoảng bị` | `2/10 lần` |
| Expected chung chung | `Hệ thống hoạt động đúng` | `Đơn hàng chuyển trạng thái CONFIRMED (AC5)` |
| Nhầm symptom/root cause | `Root cause: API trả 500` | `Root cause: webhook timeout 30s < thời gian phản hồi thực tế` |
| Gộp Severity/Priority | Chỉ ghi `Critical` | `Severity: Critical` - `Priority: P0` |
| Root cause chưa verify | Khẳng định chắc chắn | Ghi rõ `[CHƯA VERIFY]` |
| Không trace | Bỏ trống | `TC_UC012_007 / AC5` |

---

* Tài liệu này dùng chung cho toàn khóa. Khi upload vào AI Agent, giữ nguyên cả Phần D (quy tắc cho AI) để agent tuân thủ.
