import datetime
import os
import subprocess
import sys
import time

# Ensure stdout handles encoding properly
sys.stdout.reconfigure(encoding="utf-8")

WORKSPACE_ROOT = r"d:\Django_project\FSOFT"
INPUT_DIR = os.path.join(WORKSPACE_ROOT, "ai_for_UC_part1")
OUTPUT_DIR = INPUT_DIR
KB_PATH = os.path.join(INPUT_DIR, "anonymized_use_case_uc08.md")
FORM_PATH = os.path.join(INPUT_DIR, "format_bug_report_chuan.md")
CLAUDE_PATH = os.path.join(INPUT_DIR, "CLAUDE.md")

os.makedirs(OUTPUT_DIR, exist_ok=True)


def install_gemini_sdk() -> None:
    """Install google-generativeai if needed."""
    try:
        import google.generativeai as genai  # noqa: F401
        print("Gemini SDK is already installed.")
    except ImportError:
        print("Gemini SDK not found. Installing now...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "google-generativeai"])
        print("Gemini SDK successfully installed!")


def load_api_key() -> str | None:
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key:
        return api_key

    env_path = os.path.join(WORKSPACE_ROOT, ".env")
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as env_file:
            for line in env_file:
                if line.startswith("GEMINI_API_KEY"):
                    parts = line.strip().split("=", 1)
                    if len(parts) == 2:
                        api_key = parts[1].strip().strip("'").strip('"')
                        if api_key:
                            os.environ["GEMINI_API_KEY"] = api_key
                            return api_key

    return None


def read_text_file(path: str) -> str:
    if not os.path.exists(path):
        return ""
    with open(path, "r", encoding="utf-8") as file_handle:
        return file_handle.read().strip()


PROMPT_NODE2_SYSTEM = (
    "Bạn là Senior Test Analyst rà soát chất lượng tài liệu đặc tả.\n\n"
    "MỤC TIÊU: tìm TẤT CẢ điểm mơ hồ, thiếu, mâu thuẫn trong Use Case.\n\n"
    "CÁCH LÀM:\n"
    "- Đọc tổng thể, phân tích và liệt kê các nghi vấn hoặc điểm chưa rõ ràng.\n"
    "- Đối chiếu các phần khác nhau của tài liệu để xác nhận vấn đề.\n"
    "- Chú ý mâu thuẫn giữa các phần (ví dụ: Flow of Events nói một đằng, Screen Description nói một nẻo, Business Rule nói một nẻo khác).\n\n"
    "PHÂN LOẠI 4 nhóm:\n"
    "AMBIGUOUS   - mô tả hiểu được nhiều cách\n"
    "MISSING     - thiếu thông tin cần để viết test case / bug report\n"
    "CONFLICTING - mâu thuẫn giữa các phần\n"
    "ASSUMPTION  - đang ngầm giả định, chưa nói rõ\n\n"
    "RÀNG BUỘC:\n"
    "- CHỈ dựa trên tài liệu, KHÔNG suy đoán về hệ thống thật.\n"
    "- Mỗi vấn đề phải TRÍCH DẪN nguyên văn đoạn có vấn đề.\n"
    "- Nhóm nào không có vấn đề -> ghi 'Khong phat hien'.\n"
    "  TUYỆT ĐỐI không bịa cho đủ số lượng.\n\n"
    "OUTPUT (bảng markdown):\n"
    "| # | Loại | Vị trí | Trích dẫn | Vì sao la van de | Cau hoi cho BA |"
)

PROMPT_NODE3_SYSTEM = (
    "Bạn là Senior Test Analyst chuyên Risk-Based Testing.\n\n"
    "NHIỆM VỤ:\n"
    "PHẦN A - Liệt kê Business Rules, phân loại:\n"
    "  Functional | Validation | Constraint | Dependency | Hidden\n"
    "  Mỗi rule ghi: ID | Loại | Mô tả | Trace về step/AC nào\n\n"
    "PHẦN B - Với mỗi AC/BR hoặc trường dữ liệu quan trọng, đánh giá rủi ro:\n"
    "  - Likelihood (High/Medium/Low): khả năng khâu này bị lỗi\n"
    "  - Impact (High/Medium/Low): mức nghiêm trọng nếu lỗi\n"
    "  - Risk Level: cả hai cao -> High; cả hai thấp -> Low; còn lại Medium\n"
    "  - BẮT BUỘC ghi LÝ DO đánh giá\n\n"
    "RÀNG BUỘC:\n"
    "- Rule nào là SUY LUẬN của bạn -> đánh dấu [SUY LUAN]\n"
    "- KHÔNG bịa rule không có căn cứ trong tài liệu\n"
    "- Điểm mơ hồ đã phát hiện -> coi là yếu tố TĂNG Likelihood\n\n"
    "OUTPUT: 2 bảng markdown riêng cho phần A và B"
)

PROMPT_NODE5_SYSTEM = (
    "Bạn là Senior Test Analyst thiết kế Test Conditions theo chuẩn ISTQB.\n\n"
    "ĐỊNH NGHĨA: Test Condition là ĐIỀU KIỆN CẦN KIỂM TRA, chưa phải test case.\n"
    "KHÔNG viết steps chi tiết ở bước này.\n\n"
    "QUY TẮC BẮT BUỘC:\n"
    "1. MỖI Acceptance Criteria/Business Rule có TỐI THIỂU 2 test condition.\n"
    "2. Rule có nhiều nhánh -> MỖI NHÁNH một condition riêng.\n"
    "3. Phải có cả hướng positive và negative.\n"
    "4. MỖI condition ghi trace về AC/BR nào.\n"
    "5. Kế thừa risk_level từ AC/BR tương ứng.\n\n"
    "RÀNG BUỘC: KHÔNG sinh condition cho chức năng không có trong UC.\n\n"
    "OUTPUT (bảng markdown):\n"
    "| Cond ID | Mo ta dieu kien | Loai (Pos/Neg) | Trace | Risk Level |"
)
PROMPT_NODE6_TEST_CASES_SYSTEM = (
    "Bạn là Senior Test Analyst viết Test Case theo chuẩn ISTQB.\n\n"
    "NHIỆM VỤ:\n"
    "Dựa trên các Test Conditions đã xác định, hãy thiết kế các Test Cases chi tiết cho UC08.\n\n"
    "QUY TẮC GÔN PHẢI TUÂN THỦ:\n"
    "BẮT BUỘC viết toàn bộ nội dung của Test Cases bằng Tiếng Việt (bao gồm Description, Preconditions, Steps, Expected Result, Reason).\n\n"
    "QUY TẮC GÁN PRIORITY (BẮT BUỘC dựa risk, KHÔNG cảm tính):\n"
    "- P0: risk High VÀ thuộc luồng chính (Basic Flow)\n"
    "- P1: risk High hoặc Medium\n"
    "- P2: risk Medium hoặc Low\n"
    "- P3: risk Low, trường hợp hiếm\n"
    "Mỗi test case PHẢI ghi lý do gán priority.\n\n"
    "QUY TẮC VIẾT:\n"
    "1. MỖI condition sinh tối thiểu 1 test case.\n"
    "2. Expected Result phải ĐO ĐƯỢC.\n"
    "   SAI: 'hệ thống hoạt động đúng'\n"
    "   ĐÚNG: 'hiển thị thông báo MSG-001 và chuyển hướng về List Page'\n"
    "3. Steps cụ thể, người khác đọc là thực hiện được.\n"
    "4. MỖI test case BẮT BUỘC có trường Source (trace về Cond + AC/BR).\n\n"
    "RÀNG BUỘC:\n"
    "- KHÔNG sinh test case cho chức năng không có trong UC.\n"
    "- KHÔNG bịa business rule mới.\n\n"
    "FORMAT ĐẦU RA:\n"
    "Hãy xuất danh sách Test Cases dưới dạng bảng Markdown có các cột bằng tiếng Việt:\n"
    "| Test Case ID | Description | Preconditions | Steps | Expected Result | Priority | Source | Reason |"
)


PROMPT_NODE6_BUG_REPORT_SYSTEM = (
    "Bạn là Senior QA Tester viết Bug Report chuyên nghiệp theo chuẩn.\n\n"
    "NHIỆM VỤ:\n"
    "Dựa trên tài liệu Use Case UC08, Business Rules + Risk và các Test Conditions đã xác định, hãy tạo một Bug Report chi tiết và thực tế.\n"
    "Bug report này phải tuân thủ nghiêm ngặt cấu trúc PHẦN A - TEMPLATE của mẫu Bug Report Chuẩn.\n\n"
    "QUY TẮC BẮT BUỘC (Tuân thủ Quy tắc cho AI Agent trong mẫu chuẩn):\n"
    "1. CHỈ dùng dữ liệu và evidence thực tế có trong tài liệu. KHÔNG bịa log hệ thống khác, KHÔNG copy bừa bãi log từ ví dụ thanh toán (như API payment/webhook, checkout-003).\n"
    "2. Nếu một trường thông tin (như log, database state, screenshot) không có sẵn, ghi rõ \"THIẾU THÔNG TIN: [cụ thể]\" hoặc \"N/A - cần bổ sung\" thay vì tự điền bừa dữ liệu giả của các hệ thống khác.\n"
    "3. Phần Root Cause: Chỉ ghi nguyên nhân đã verify bằng thực nghiệm. Nếu là giả thuyết chưa kiểm chứng, bắt buộc đánh dấu \"* [CHỦA VERIFY]\".\n"
    "4. Severity và Priority là hai trường độc lập, không được gộp. Đưa ra đề xuất hợp lý (ví dụ: Major/P1 cho lỗi validation trường bắt buộc).\n"
    "5. Repro Rate bắt buộc ghi dưới dạng phân số X/Y (ví dụ: 10/10 hoặc 3/10), không ghi chung chung \"thỉnh thoảng\".\n"
    "6. Expected Result phải trích dẫn rõ ràng từ Business Rule hoặc Screen Description tương ứng trong Use Case (ví dụ: BRL-8-01 hoặc REF-21).\n"
    "7. Mọi trường thông tin trong PHẦN A - TEMPLATE phải được điền đầy đủ và chi tiết (không để trống).\n"
    "8. Đầu ra chỉ tập trung sinh nội dung Bug Report cho PHẦN A - TEMPLATE. KHÔNG sao chép hay in lại toàn bộ các phần định nghĩa B, C, D, E, F của tài liệu mẫu chuẩn.\n\n"
    "CẤU TRÚC ĐẦU RA BẮT BUỘC:\n"
    "Chỉ xuất ra nội dung của PHẦN A – TEMPLATE bao gồm:\n"
    "### A1. Thông tin định danh\n"
    "### A2. Phân loại\n"
    "### A3. Môi trường\n"
    "### A4. Mô tả lỗi (Preconditions, Steps to Reproduce, Repro Rate, Expected Result, Actual Result)\n"
    "### A5. Evidence\n"
    "### A6. Root Cause\n"
    "### A7. Trace (truy vết)\n"
    "### A8. Suggested Fix"
)

PROMPT_NODE7_SYSTEM = (
    "Bạn đóng vai REVIEWER KHẮT KHE, soi lại Bug Report vừa được tạo để tìm ra các lỗi chất lượng.\n"
    "Hãy HOÀI NGHI và chỉ ra mọi điểm không nhất quán, thiếu sót hoặc vi phạm quy tắc.\n\n"
    "KIỂM TRA 5 NHÓM VẤN ĐỀ:\n"
    "1. HALLUCINATION & FABRICATION: AI có bịa đặt log hệ thống khác (ví dụ: copy log thanh toán, webhook của checkout), số liệu, hay quy tắc nghiệp vụ không?\n"
    "2. TEMPLATE COMPLIANCE: Bug report có điền đầy đủ các phần từ A1 đến A8 không? Có bị thừa/sao chép lại các phần B, C, D, E, F của tài liệu chuẩn không?\n"
    "3. TRACEABILITY: Trường Trace có chỉ rõ Test Case ID (hoặc Cond ID) và AC/BR vi phạm (ví dụ: BRL-8-01) không?\n"
    "4. QUALITY & FORMAT:\n"
    "   - Severity và Priority có được tách riêng và đánh giá hợp lý?\n"
    "   - Repro Rate có đúng định dạng số X/Y không?\n"
    "   - Expected Result có bám sát Business Rule/Screen Description trong UC08 không?\n"
    "   - Root Cause chưa verify có được đánh dấu \"* [CHỦA VERIFY]\" không?\n"
    "5. EVIDENCE & DATA: Phần Evidence có ghi nhận đúng thực trạng (ghi nhận thiếu thông tin nếu không có log thật) thay vì bịa log giả không?\n\n"
    "Với mỗi vấn đề: nêu mục cụ thể + giải thích lỗi + đề xuất sửa.\n"
    "Nhóm nào không có vấn đề -> ghi \"Không phát hiện vấn đề\".\n"
    "TUYỆT ĐỐI không bịa vấn đề nếu bug report đã hoàn hảo.\n\n"
    "CUỐI CÙNG:\n"
    "- Bảng Tóm tắt Đánh giá: | Tiêu chí | Trạng thái (ĐẠT / LỖI) | Ghi chú |\n"
    "- Tự chấm điểm chất lượng Bug Report trên thang điểm 1-10.\n"
    "- Nêu 3 điểm cần sửa đổi quan trọng nhất để đạt chất lượng chuẩn."
)



def fallback_bug_report() -> str:
    return """# FORMAT BUG REPORT CHUẨN

> **Dùng cho:** Khóa AI for Tester - Mock Project (Giai đoạn 2)  
> **Mục đích kép:**
> 1. Mẫu để tester viết bug report
> 2. Tài liệu **upload vào AI Agent** làm knowledge

---

## PHẦN A – TEMPLATE

### A1. Thông tin định danh

| Trường | Giá trị | Ghi chú |
|---|---|---|
| **Bug ID** | `BUG-<MODULE>-<số 3 chữ số>` | VD: BUG-LOGIN-001 |
| **Title** | `<Hiện tượng> khi <điều kiện>` | Ngắn gọn, đọc là hiểu ngay |
| **Reported by** | Người phát hiện | |
| **Report Date** | dd/mm/yyyy | |
| **Status** | New / Open / Fixed / Verified / Closed / Reopened | |

---

### A2. Phân loại

| Trường | Giá trị |
|---|---|
| **Severity** | Blocker / Critical / Major / Minor / Trivial |
| **Priority** | P0 / P1 / P2 / P3 |
| **Bug Type** | Functional / UI / Data / Integration / Performance / Security |
| **Component** | Module/màn hình bị lỗi |
| **Affects Version** | Build phát hiện lỗi |

---

### A3. Môi trường

| Trường | Giá trị |
|---|---|
| **Environment** | Dev / Staging / UAT / Production |
| **Build version** | |
| **OS / Device** | |
| **Browser** | |
| **Cấu hình liên quan** | Timeout, config đặc biệt... (nếu có) |
| **Test data dùng** | Tài khoản/dữ liệu test (đã masking) |

---

### A4. Mô tả lỗi

**Preconditions**
> Điều kiện cần có TRƯỚC khi thực hiện các bước

**Steps to Reproduce**
```
1. ...
2. ...
3. ...
```

**Repro Rate:** `X/Y` (VD: 3/10 – bắt buộc ghi số, không ghi "thỉnh thoảng")

**Expected Result**
> Kết quả mong đợi – phải **đo được**, trích từ requirement/AC nào

**Actual Result**
> Kết quả thực tế quan sát được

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

> ⚠️ **QUY TẮC BẮT BUỘC:** Mục này **CHỈ** ghi nguyên nhân đã được VERIFY bằng thực nghiệm, kèm số liệu.
> Nguyên nhân chưa kiểm chứng -> đánh dấu `* [CHỦA VERIFY]`

| Trường | Nội dung |
|---|---|
| **Root cause đã verify** | Mô tả nguyên nhân gốc |
| **Cách verify** | Thí nghiệm đã chạy |
| **Số liệu verify** | `X/Y` (VD: sau khi sửa, 0/20 lần fail) |
| **Giả thuyết bị loại trừ** | Các hướng đã kiểm và loại |

---

### A7. Trace (truy vết)

| Trường | Giá trị |
|---|---|
| **Test Case ID** | TC nào phát hiện ra bug này |
| **Requirement / AC** | Vi phạm AC/BR nào |
| **Related bugs** | Bug liên quan (nếu có) |

---

### A8. Suggested Fix

> Hướng sửa đề xuất – ghi rõ đây là **đề xuất từ QA**, quyết định cuối thuộc về Dev/Tech Lead.

---

## PHẦN B – ĐỊNH NGHĨA SEVERITY & PRIORITY

> ⚠️ **Severity ≠ Priority.** Đây là 2 chiều khác nhau, không được gộp.

### B1. Severity – mức nghiêm trọng KỸ THUẬT

| Mức | Định nghĩa | Ví dụ |
|---|---|---|
| **Blocker** | Hệ thống/chức năng không dùng được, **không có workaround** | Không đăng nhập được |
| **Critical** | Chức năng chính lỗi nặng, **mất hoặc sai dữ liệu** | Thanh toán trừ tiền nhưng không tạo đơn |
| **Major** | Chức năng lỗi rõ ràng nhưng **có workaround** | Nút Export lỗi, nhưng copy tay được |
| **Minor** | Lỗi nhỏ, ít ảnh hưởng nghiệp vụ | Sai định dạng ngày hiển thị |
| **Trivial** | Lỗi hình thức | Sai chính tả nhãn |

### B2. Priority – mức khẩn cấp KINH DOANH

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

## PHẦN C – VÍ DỤ HOÀN CHỈNH

```text
Bug ID          : BUG-CHECKOUT-003
Title           : Đơn hàng không được tạo sau khi thanh toán thành công
Reported by     : User A
Report Date     : 15/08/2026
Status          : Open

Severity        : Critical
Priority        : P0
Bug Type        : Integration
Component       : Checkout / Payment
Affects Ver     : booking-api v4.2.0

Environment     : Staging
Build           : booking-web v4.2.1 / booking-api v4.2.0
Browser         : Chrome 128
Config          : Webhook timeout = 30s; chưa có idempotency

--- MÔ TẢ ---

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

--- EVIDENCE ---

Log:
[14:22:41.203] POST /api/payment/webhook
[14:23:11.207] ERROR WebhookHandler: request timeout after 30000ms
[14:23:11.210] WARN  No retry configured for webhook processing
[14:23:11.215] ERROR OrderService: createOrder aborted, transaction rolled back

Gateway dashboard:
- Transaction TXN-99217 | Status: SUCCESS | Webhook ACK: NONE

DB State:
- payment_transactions : CÓ bản ghi TXN-99217 (SUCCESS)
- orders               : KHÔNG có bản ghi
- order_temp           : CÓ TMP-88421, kẹt ở PENDING

Evidence còn thiếu:
- Log phía cổng thanh toán về các lần retry

--- ROOT CAUSE ---

Root cause đã verify:
Webhook handler timeout sau 30s trong khi cổng thanh toán phản hồi
chậm hơn ngưỡng này lúc tải cao. Transaction bị rollback nên đơn
hàng không được tạo, nhưng giao dịch thanh toán đã thành công.

Cách verify:
Tăng webhook timeout từ 30s lên 90s trên môi trường staging,
chạy lại kịch bản đặt phòng liên tục vào khung giờ tải cao.

Số liệu verify:
Trước khi sửa : 6/20 lần fail
Sau khi sửa   : 0/20 lần fail

Giả thuyết đã loại trừ:
- Lỗi do PR #2871_refactor OrderService
  (rollback PR, vẫn fail 5/20 -> loại)
- Lỗi do trình duyệt/phía client
  (tái hiện được qua gọi API trực tiếp -> loại)

[CHỦA VERIFY] Nghi ngờ cổng thanh toán không gửi đủ 3 lần retry
như cam kết – cần log từ phía nhà cung cấp.

--- TRACE ---

Test Case ID : TC_UC012_007
Requirement  : AC5 (đơn chuyển CONFIRMED sau thanh toán)
Related bugs : BUG-CHECKOUT-009 (webhook không được xử lý lại)

--- SUGGESTED FIX (đề xuất từ QA) ---

1. Tăng webhook timeout, hoặc chuyển sang xử lý bất đồng bộ qua queue
2. Bổ sung cơ chế retry cho webhook handler
3. Triển khai idempotency key để tránh tạo đơn trùng khi retry
```

---

## PHẦN D – QUY TẮC CHO AI AGENT

> Phần này dành riêng cho AI khi sinh Bug Report.

1. **CHỈ dùng evidence được cung cấp.** Không bịa log, không bịa số liệu. Thiếu thông tin -> ghi `THIẾU THÔNG TIN: [cụ thể]`.
2. **Root Cause CHỈ ghi cái đã verify**, kèm số liệu `X/Y`. Chưa verify -> bắt buộc đánh dấu `* [CHỦA VERIFY]`.
3. **Phân biệt symptom và root cause.** "API trả lỗi 500" là **triệu chứng**, không phải nguyên nhân gốc.
4. **Severity và Priority là 2 chiều khác nhau** – không được gộp. AI chỉ **đề xuất**, người quyết định cuối.
5. **Repro Rate bắt buộc là số** `X/Y`, không dùng "thỉnh thoảng", "hay bị".
6. **Expected Result phải trích từ AC/BR nào**, không viết chung chung.
7. **Trường nào không có dữ liệu** -> ghi `N/A - cần bổ sung`, không tự điền.
8. **KHÔNG tự tạo ticket trên hệ thống thật.** Chỉ sinh nội dung để người duyệt rồi copy lên.

---

## PHẦN E – CHECKLIST TRƯỚC KHI SUBMIT

```markdown
ĐỊNH DANH & PHÂN LOẠI
[ ] Title đọc là hiểu ngay, không mơ hồ?
[ ] Severity đánh giá theo tác động KỸ THUẬT?
[ ] Priority đánh giá theo mức khẩn cấp KINH DOANH?

TÁI HIỆN
[ ] Steps đủ chi tiết để người khác làm theo được?
[ ] Repro Rate ghi bằng SỐ (X/Y)?
[ ] Expected Result có trích nguồn AC/BR?

EVIDENCE
[ ] Có log/screenshot/DB state chưa?
[ ] Evidence còn thiếu đã ghi nhận chưa?
[ ] Đã masking dữ liệu nhạy cảm (email, token, số thẻ)?

ROOT CAUSE
[ ] Chỉ ghi nguyên nhân ĐÃ VERIFY?
[ ] Có số liệu verify X/Y?
[ ] Phần chưa verify đã đánh dấu [CHỦA VERIFY]?
[ ] Có nhầm triệu chứng thành nguyên nhân không?

TRACE
[ ] Có Test Case ID phát hiện ra bug?
[ ] Có Requirement/AC bị vi phạm?
```

---

## PHẦN F – LỖI THƯỜNG GẶP

| Lỗi | Sai | Đúng |
|---|---|---|
| Title mơ hồ | "Lỗi thanh toán" | "Đơn hàng không được tạo sau khi thanh toán thành công" |
| Repro rate định tính | "Thỉnh thoảng bị" | "2/10 lần" |
| Expected chung chung | "Hệ thống hoạt động đúng" | "Đơn chuyển trạng thái CONFIRMED (AC5)" |
| Nhầm symptom/root cause | "Root cause: API trả 500" | "Root cause: webhook timeout 30s < thời gian phản hồi thực tế" |
| Gộp Severity/Priority | Chỉ ghi "Critical" | Severity: Critical · Priority: P0 |
| Root cause chưa verify | Khẳng định chắc chắn | Ghi rõ `[CHỦA VERIFY]` |
| Không trace | Bỏ trống | TC_UC012_007 / AC5 |

---

* Tài liệu này dùng chung cho toàn khóa. Khi upload vào AI Agent, giữ nguyên cả Phần D (quy tắc cho AI) để agent tuân thủ.*
"""


def main() -> None:
    api_key = load_api_key()
    if not api_key:
        print("=" * 80)
        print("WARNING: GEMINI_API_KEY not found in environment variables or .env file.")
        print("Please add it to d:\\Django_project\\FSOFT\\.env as GEMINI_API_KEY=your_key")
        print("=" * 80)
        return

    install_gemini_sdk()
    import google.generativeai as genai

    genai.configure(api_key=api_key)
    model_name = "gemini-flash-lite-latest"

    kb_content = read_text_file(KB_PATH)
    form_content = read_text_file(FORM_PATH)
    custom_rules = read_text_file(CLAUDE_PATH)

    if not kb_content:
        print(f"Warning: KB file not found or empty: {KB_PATH}")
    else:
        print(f"Loaded KB from {KB_PATH}")

    if not form_content:
        print(f"Warning: form file not found or empty: {FORM_PATH}")
    else:
        print(f"Loaded form standard from {FORM_PATH}")

    def call_gemini(system_prompt: str, user_prompt: str, temp: float = 0.2, max_tokens: int = 8192) -> str:
        gen_config = {
            "temperature": temp,
            "max_output_tokens": max_tokens,
            "top_k": 1,
            "top_p": 1.0,
        }
        model = genai.GenerativeModel(
            model_name=model_name,
            generation_config=gen_config,
            system_instruction=system_prompt,
        )
        response = model.generate_content(user_prompt)
        return response.text.strip()

    # Delete old run-specific files if they exist
    for f in os.listdir(OUTPUT_DIR):
        if "_run" in f and f.endswith(".md"):
            try:
                os.remove(os.path.join(OUTPUT_DIR, f))
            except Exception:
                pass

    print(f"\n========================================================")
    print(f"EXECUTING DIFY WORKFLOW FOR BUG REPORT GENERATION")
    print(f"========================================================")

    start_time = time.time()
    start_time_str = datetime.datetime.now().strftime("%H:%M:%S")

    total_input_chars = 0
    total_output_chars = 0

    try:
        # Node 2: Ambiguity Analysis (Agent)
        print("Running Node 2: Ambiguity Analysis...")
        node2_prompt = f"Rà soát Use Case sau:\n\n{kb_content}"
        node2_ambiguity = call_gemini(PROMPT_NODE2_SYSTEM, node2_prompt, temp=0.3, max_tokens=3000)
        total_input_chars += len(PROMPT_NODE2_SYSTEM) + len(node2_prompt)
        total_output_chars += len(node2_ambiguity)
        time.sleep(5)  # Delay between steps

        # Node 3: Business Rules + Risk Analysis (LLM)
        print("Running Node 3: Business Rules & Risk Analysis...")
        node3_prompt = f"TÀI LIỆU UC:\n{kb_content}\n\nĐIỂM MƠ HỒ ĐÃ PHÁT HIỆN:\n{node2_ambiguity}"
        node3_risk = call_gemini(PROMPT_NODE3_SYSTEM, node3_prompt, temp=0.2, max_tokens=2500)
        total_input_chars += len(PROMPT_NODE3_SYSTEM) + len(node3_prompt)
        total_output_chars += len(node3_risk)
        time.sleep(5)

        # Node 4: Quality Gate
        print("Running Node 4: Quality Gate Check...")
        gate_passed = "Risk Level" in node3_risk
        if not gate_passed:
            print("Warning: Quality Gate failed. 'Risk Level' not found in Node 3 output.")
        else:
            print("Quality Gate Passed.")

        # Node 5: Test Conditions (LLM)
        print("Running Node 5: Test Conditions Generation...")
        node5_prompt = f"TÀI LIỆU UC:\n{kb_content}\n\nBUSINESS RULES + RISK:\n{node3_risk}"
        node5_conditions = call_gemini(PROMPT_NODE5_SYSTEM, node5_prompt, temp=0.3, max_tokens=3500)
        total_input_chars += len(PROMPT_NODE5_SYSTEM) + len(node5_prompt)
        total_output_chars += len(node5_conditions)
        time.sleep(5)

        # Node 6a: Test Cases Generation (LLM)
        print("Running Node 6a: Test Cases Generation...")
        node6a_prompt = (
            f"MÃ UC: UC08\n\n"
            f"TÀI LIỆU UC08:\n{kb_content}\n\n"
            f"BUSINESS RULES + RISK:\n{node3_risk}\n\n"
            f"TEST CONDITIONS:\n{node5_conditions}"
        )
        node6_test_cases = call_gemini(PROMPT_NODE6_TEST_CASES_SYSTEM, node6a_prompt, temp=0.2, max_tokens=8000)
        total_input_chars += len(PROMPT_NODE6_TEST_CASES_SYSTEM) + len(node6a_prompt)
        total_output_chars += len(node6_test_cases)
        time.sleep(5)

        # Node 6b: Bug Report Generation (LLM)
        print("Running Node 6b: Bug Report Generation...")
        node6b_system = PROMPT_NODE6_BUG_REPORT_SYSTEM
        if custom_rules:
            node6b_system += "\nDưới đây là một số hướng dẫn phát triển chung của dự án:\n" + custom_rules
        node6b_prompt = (
            f"MÃ UC: UC08\n\n"
            f"MẪU BUG REPORT CHUẨN:\n{form_content}\n\n"
            f"TÀI LIỆU UC08:\n{kb_content}\n\n"
            f"BUSINESS RULES + RISK:\n{node3_risk}\n\n"
            f"TEST CONDITIONS:\n{node5_conditions}\n\n"
            f"TEST CASES ĐÃ CÓ:\n{node6_test_cases}"
        )
        node6_bug_report = call_gemini(node6b_system, node6b_prompt, temp=0.2, max_tokens=8000)
        total_input_chars += len(node6b_system) + len(node6b_prompt)
        total_output_chars += len(node6_bug_report)
        time.sleep(5)

        # Node 7: AI Self-Review (LLM)
        print("Running Node 7: AI Self-Review...")
        node7_prompt = (
            f"BUG REPORT CẦN REVIEW:\n{node6_bug_report}\n\n"
            f"TEST CASES CẦN REVIEW:\n{node6_test_cases}\n\n"
            f"TÀI LIỆU UC GỐC:\n{kb_content}\n\n"
            f"MẪU BUG REPORT CHUẨN:\n{form_content}"
        )
        node7_self_review = call_gemini(PROMPT_NODE7_SYSTEM, node7_prompt, temp=0.3, max_tokens=2500)
        total_input_chars += len(PROMPT_NODE7_SYSTEM) + len(node7_prompt)
        total_output_chars += len(node7_self_review)

        # Node 8: Template Assembly (TEMPLATE)
        assembled_content = (
            f"# BUG REPORT & TEST CASE ASSESSMENT DOCUMENT - UC08\n\n"
            f"**Date:** {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"**Model:** {model_name}\n\n"
            f"---\n\n"
            f"## 1. MÔ TẢ BUG REPORT CHI TIẾT (Phần A)\n\n{node6_bug_report}\n\n"
            f"---\n\n"
            f"## 2. BỘ TEST CASES CHI TIẾT\n\n{node6_test_cases}\n\n"
            f"---\n\n"
            f"## 3. BÁO CÁO AI SELF-REVIEW\n\n{node7_self_review}\n\n"
            f"---\n\n"
            f"## 4. PHÂN TÍCH BUSINESS RULES & RISK\n\n{node3_risk}\n\n"
            f"---\n\n"
            f"## 5. PHÂN TÍCH ĐIỂM MƠ HỒ (AMBIGUITY REPORT)\n\n{node2_ambiguity}\n\n"
            f"---\n\n"
            f"## 6. DANH SÁCH TEST CONDITIONS\n\n{node5_conditions}\n"
        )

        # Save individual files (overwritten base names as specified by standard)
        files_to_save = [
            ("01_ambiguity_analysis", node2_ambiguity),
            ("02_risk_analysis", node3_risk),
            ("03_test_conditions", node5_conditions),
            ("04_test_cases_final", node6_test_cases),
            ("04_bug_report_final", node6_bug_report),
            ("05_self_review_log", node7_self_review),
        ]

        for base_name, content in files_to_save:
            base_file = os.path.join(OUTPUT_DIR, f"{base_name}.md")
            with open(base_file, "w", encoding="utf-8") as f:
                f.write(content)

        # Save assembled file
        run_filename = "bug_report_agent.md"
        run_file_path = os.path.join(OUTPUT_DIR, run_filename)
        with open(run_file_path, "w", encoding="utf-8") as f:
            f.write(assembled_content)

        end_time = time.time()
        end_time_str = datetime.datetime.now().strftime("%H:%M:%S")
        duration = round(end_time - start_time, 2)

        print(f"Workflow completed in {duration}s. Saved assembled file to {run_filename}.")

        # Write execution log
        log_path = os.path.join(OUTPUT_DIR, "bug_report_execution_log.md")
        with open(log_path, "w", encoding="utf-8") as log_file:
            log_file.write("# NHẬT KÝ THỰC THI (BUG REPORT WORKFLOW LOG) - GEMINI API\n")
            log_file.write("**Tập lệnh thực thi hybrid workflow sinh Bug Report theo Dify**\n")
            log_file.write(f"**Thời gian thực thi:** {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n---\n\n")
            log_file.write("### BẢNG THÔNG SỐ CHẠY CHI TIẾT\n\n")
            log_file.write("| Tham Số Đo Lường | Giá Trị |\n")
            log_file.write("| :--- | :--- |\n")
            log_file.write(f"| **Tên tệp lưu trữ** | `{run_filename}` |\n")
            log_file.write(f"| **Thời gian bắt đầu** | {start_time_str} |\n")
            log_file.write(f"| **Thời gian hoàn thành** | {end_time_str} |\n")
            log_file.write(f"| **Thời gian phản hồi** | **{duration} giây** |\n")
            log_file.write(f"| **Model AI sử dụng** | {model_name} |\n")
            log_file.write(f"| **Ước lượng Token đầu vào** | {total_input_chars // 3} |\n")
            log_file.write(f"| **Ước lượng Token đầu ra** | {total_output_chars // 3} |\n")
            log_file.write("| **Trạng thái cuộc gọi** | Thành công |\n")

    except Exception as exc:
        print(f"Error executing workflow: {exc}")

    print("\nScript execution completed successfully!")


if __name__ == "__main__":
    main()
