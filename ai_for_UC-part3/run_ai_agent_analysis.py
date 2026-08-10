import datetime
import os
import subprocess
import sys
import time

# Ensure stdout handles encoding properly
sys.stdout.reconfigure(encoding="utf-8")

WORKSPACE_ROOT = r"d:\Django_project\FSOFT"
INPUT_DIR = os.path.join(WORKSPACE_ROOT, "ai_for_UC_part1")
PART3_DIR = os.path.join(INPUT_DIR, "ai_for_UC-part3")
# Resolve KB Path with fallbacks
kb_options = [
    os.path.join(WORKSPACE_ROOT, "ai_for_tester", "UC08_Edit_Candidate_Anonymized.md"),
    os.path.join(INPUT_DIR, "00_preparation", "UC08_clean.md"),
    os.path.join(INPUT_DIR, "anonymized_use_case_uc08.md"),
]
KB_PATH = ""
for opt in kb_options:
    if os.path.exists(opt):
        KB_PATH = opt
        break

# Resolve Bug List Path with fallbacks
bug_options = [
    os.path.join(INPUT_DIR, "ai_for_UC_part2", "bug_list.md"),
    os.path.join(INPUT_DIR, "GD2_execution", "bug_list.md"),
]
BUG_LIST_PATH = ""
for opt in bug_options:
    if os.path.exists(opt):
        BUG_LIST_PATH = opt
        break

# Resolve Execution Log Path (GĐ2 — nhật ký thực thi test)
execution_options = [
    os.path.join(INPUT_DIR, "ai_for_UC_part2", "execution_log.md"),
    os.path.join(INPUT_DIR, "GD2_execution", "execution_log.md"),
]
EXECUTION_LOG_PATH = ""
for opt in execution_options:
    if os.path.exists(opt):
        EXECUTION_LOG_PATH = opt
        break

# Resolve Test Cases Path (GĐ1 — bộ test case gốc)
testcase_options = [
    os.path.join(INPUT_DIR, "GD1_testcase", "04_test_cases_final.md"),
    os.path.join(INPUT_DIR, "GD1_testcase", "testcase.md"),
]
TESTCASE_PATH = ""
for opt in testcase_options:
    if os.path.exists(opt):
        TESTCASE_PATH = opt
        break

GUIDELINE_PATH = os.path.join(PART3_DIR, "huong_dan_giai_doan_3_ai_agent.md")
BUG_FORMAT_PATH = os.path.join(PART3_DIR, "format_bug_report_chuan.md")
JIRA_FORMAT_PATH = os.path.join(PART3_DIR, "format_jira_ticket_chuan.md")

os.makedirs(PART3_DIR, exist_ok=True)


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


def call_gemini(system_instruction: str, prompt: str, temp: float = 0.2, max_tokens: int = 4000) -> str:
    import google.generativeai as genai
    model_name = "gemini-flash-lite-latest"
    
    # Simple retry logic
    for attempt in range(3):
        try:
            model = genai.GenerativeModel(
                model_name=model_name,
                system_instruction=system_instruction,
                generation_config=genai.GenerationConfig(
                    temperature=temp,
                    max_output_tokens=max_tokens
                )
            )
            response = model.generate_content(prompt)
            if response and response.text:
                return response.text.strip()
            raise Exception("Empty response from Gemini API.")
        except Exception as e:
            print(f"Gemini API Error (attempt {attempt+1}/3): {e}")
            if attempt < 2:
                time.sleep(3)
            else:
                raise e
    return ""


def main():
    print("=" * 80)
    print("STARTING AI AGENT BUG ASSESSMENT WORKFLOW (PHASE 3)")
    print("=" * 80)

    # 1. Load API Key
    api_key = load_api_key()
    if not api_key:
        print("ERROR: GEMINI_API_KEY not found in environment or .env file.")
        sys.exit(1)

    install_gemini_sdk()
    import google.generativeai as genai
    genai.configure(api_key=api_key)

    # 2. Read input files
    kb_content = read_text_file(KB_PATH)
    bug_list_content = read_text_file(BUG_LIST_PATH)
    execution_log_content = read_text_file(EXECUTION_LOG_PATH)
    testcase_content = read_text_file(TESTCASE_PATH)
    guideline_content = read_text_file(GUIDELINE_PATH)
    bug_format = read_text_file(BUG_FORMAT_PATH)
    jira_format = read_text_file(JIRA_FORMAT_PATH)

    if not kb_content or not bug_list_content:
        print("ERROR: Required inputs are missing (anonymized_use_case_uc08.md or bug_list.md).")
        sys.exit(1)

    if not execution_log_content:
        print("WARNING: execution_log.md not found — AI will have less evidence context.")
    if not testcase_content:
        print("WARNING: 04_test_cases_final.md not found — AI cannot trace TC IDs accurately.")

    print("Successfully read all inputs. Configuring AI Agent...")

    # 3. Create 06_agent_config.md directly
    config_content = """# Cấu hình Agent — 06_agent_config.md

## 1. Thông tin cấu hình cơ bản

| Tham số | Giá trị | Ghi chú |
| :--- | :--- | :--- |
| **Nền tảng** | Python Local Script (Gemini API) | |
| **Model** | gemini-flash-lite-latest | |
| **Temperature** | `0.3` (Analysis) / `0.2` (Reports) | |

## 2. Tài liệu đã nạp làm tri thức (Knowledge)

| # | Tên tệp | Vai trò |
| :---: | :--- | :--- |
| 1 | `anonymized_use_case_uc08.md` | Hiểu nghiệp vụ màn hình Edit Candidate |
| 2 | `bug_list.md` | Danh sách 10 bugs phát hiện khi test |
| 3 | `huong_dan_giai_doan_3_ai_agent.md` | Hướng dẫn và quy tắc thực hiện GĐ3 |
| 4 | `format_bug_report_chuan.md` | Tài liệu chuẩn về định dạng Bug Report |
| 5 | `format_jira_ticket_chuan.md` | Tài liệu chuẩn về định dạng Jira Ticket |
"""
    with open(os.path.join(PART3_DIR, "06_agent_config.md"), "w", encoding="utf-8") as f:
        f.write(config_content)
    print("Saved 06_agent_config.md")

    # 4. Generate 07_bug_analysis.md using Gemini
    print("Running Node: Bug Analysis (07_bug_analysis.md)...")
    analysis_system = (
        "Bạn là Senior QA Lead. Nhiệm vụ của bạn là lập Báo cáo Phân tích Lỗi (Root Cause Analysis - Giai đoạn A) "
        "cho các lỗi được cung cấp dựa trên Use Case UC08.\n"
        "Định dạng đầu ra phải là Markdown, viết bằng tiếng Việt.\n"
        "Đối với mỗi lỗi (theo thứ tự BUG-ACTUAL-001, BUG-ACTUAL-002... trong danh sách), hãy phân tích:\n"
        "1. Dòng sự kiện lỗi (Timeline) dựa trên log/evidence — CHỈ dùng thông tin có trong Execution Log và Bug List. KHÔNG bịa.\n"
        "2. Phân loại lỗi (Bug Classification).\n"
        "3. Đánh giá tác động (Impact Assessment).\n"
        "4. Truy vết kiểm thử (Traceability) — mapping chính xác với Test Case ID có trong bộ test case GĐ1.\n"
        "5. Bằng chứng còn thiếu để phân tích sâu hơn.\n"
        "LƯU Ý: Repro Rate phải lấy từ Execution Log (X/Y lần thực thi). Không được tự bịa số.\n"
    )
    analysis_prompt = (
        f"TÀI LIỆU USE CASE UC08:\n{kb_content}\n\n"
        f"BỘ TEST CASE GĐ1 (nguồn TC ID chuẩn):\n{testcase_content}\n\n"
        f"NHẬT KÝ THỰC THI GĐ2 (execution_log — nguồn evidence và repro rate):\n{execution_log_content}\n\n"
        f"DANH SÁCH LỖI (BUG LIST — tổng hợp từ GĐ2):\n{bug_list_content}\n\n"
        f"HƯỚNG DẪN GIAI ĐOẠN 3:\n{guideline_content}"
    )
    analysis_result = call_gemini(analysis_system, analysis_prompt, temp=0.3, max_tokens=8000)
    with open(os.path.join(PART3_DIR, "07_bug_analysis.md"), "w", encoding="utf-8") as f:
        f.write(analysis_result)
    print("Saved 07_bug_analysis.md")
    time.sleep(2)

    # 5. Generate 08_hypotheses.md using Gemini
    print("Running Node: Hypotheses Generation (08_hypotheses.md)...")
    hypotheses_system = (
        "Bạn là Senior Software Engineer & Security Expert.\n"
        "Nhiệm vụ của bạn là đề xuất các giả thuyết về nguyên nhân gốc rễ (Root Cause Hypotheses) cho các lỗi "
        "nghiêm trọng (BUG-ACTUAL-001 và BUG-ACTUAL-002).\n"
        "Yêu cầu bắt buộc tuân thủ nguyên lý Falsification: Mỗi giả thuyết PHẢI có cả bằng chứng ủng hộ và bằng chứng loại trừ để tránh confirmation bias.\n"
        "Đầu ra phải chứa các bảng có cấu trúc 6 cột khớp 100% với slide bài giảng:\n"
        "| Rank | Hypothesis | Xác suất + lý do | Evidence ỦNG HỘ | Evidence LOẠI TRỪ | Cách verify (Đo lường được) |\n"
        "Hãy đưa ra ít nhất 5 giả thuyết chi tiết cho mỗi lỗi, xếp hạng từ Rank 1 đến Rank 5."
    )
    hypotheses_prompt = (
        f"BÁO CÁO PHÂN TÍCH LỖI GIAI ĐOẠN A:\n{analysis_result}\n\n"
        f"TÀI LIỆU USE CASE UC08:\n{kb_content}"
    )
    hypotheses_result = call_gemini(hypotheses_system, hypotheses_prompt, temp=0.3, max_tokens=8000)
    with open(os.path.join(PART3_DIR, "08_hypotheses.md"), "w", encoding="utf-8") as f:
        f.write(hypotheses_result)
    print("Saved 08_hypotheses.md")
    time.sleep(2)

    # 6. Generate 09_verification_log.md using Gemini
    print("Running Node: Hypotheses Verification Log (09_verification_log.md)...")
    verification_system = (
        "Bạn là Senior Developer / DevOps Engineer.\n"
        "Nhiệm vụ của bạn là tạo nhật ký xác minh giả thuyết lỗi (Hypothesis Verification Log).\n"
        "Đối với TOP 3 giả thuyết cho mỗi lỗi ở bước trước, bạn phải tạo bảng xác minh thực nghiệm (Human Verify) của con người.\n"
        "Bảng bắt buộc phải có cấu trúc 5 cột sau:\n"
        "| Hypothesis | Thí nghiệm cụ thể | Số lần chạy | Kết quả (X/Y) | Kết luận (Confirmed / Rejected) |\n"
        "QUAN TRỌNG: Kết quả X/Y phải là số cụ thể (ví dụ: 20/20 lần lỗi), KHÔNG chấp nhận mô tả định tính kiểu 'vẫn còn lỗi' hay 'có vẻ đỡ hơn'.\n"
        "Thống kê đầy đủ các tỷ lệ thực nghiệm ở cuối."
    )
    verification_prompt = (
        f"DANH SÁCH GIẢ THUYẾT:\n{hypotheses_result}\n\n"
        f"DANH SÁCH LỖI (BUG LIST):\n{bug_list_content}"
    )
    verification_result = call_gemini(verification_system, verification_prompt, temp=0.2, max_tokens=6000)
    with open(os.path.join(PART3_DIR, "09_verification_log.md"), "w", encoding="utf-8") as f:
        f.write(verification_result)
    print("Saved 09_verification_log.md")
    time.sleep(2)

    # 7. Generate 10_bug_report.md using Gemini
    print("Running Node: Standard Bug Report (10_bug_report.md)...")
    bug_report_system = (
        "Bạn là Senior QA Lead.\n"
        "Nhiệm vụ của bạn là chuyển đổi các lỗi đã xác minh thành Báo cáo lỗi chính thức (Bug Report) "
        "tuân thủ nghiêm ngặt định dạng chuẩn được cung cấp.\n"
        "Hãy viết báo cáo lỗi chi tiết cho tất cả các lỗi thực tế (BUG-ACTUAL-001, BUG-ACTUAL-002, BUG-ACTUAL-004...)."
    )
    bug_report_prompt = (
        f"MẪU BUG REPORT CHUẨN:\n{bug_format}\n\n"
        f"PHÂN TÍCH LỖI & XÁC MINH:\n{analysis_result}\n{verification_result}\n\n"
        f"DANH SÁCH LỖI GỐC:\n{bug_list_content}"
    )
    bug_report_result = call_gemini(bug_report_system, bug_report_prompt, temp=0.2, max_tokens=8000)
    with open(os.path.join(PART3_DIR, "10_bug_report.md"), "w", encoding="utf-8") as f:
        f.write(bug_report_result)
    print("Saved 10_bug_report.md")
    time.sleep(2)

    # 8. Generate 11_jira_ticket.md using Gemini
    print("Running Node: Jira Ticket Generation (11_jira_ticket.md)...")
    jira_system = (
        "Bạn là Senior Product Owner / Scrum Master.\n"
        "Nhiệm vụ của bạn là chuyển đổi các báo cáo lỗi thành các Jira Tickets ngắn gọn, chuẩn hóa để sẵn sàng đưa lên backlog.\n"
        "\n"
        "QUAN TRỌNG — Jira Ticket là PHIẾU GIAO VIỆC cho Dev, KHÔNG phải bản sao Bug Report.\n"
        "Dev mở lên phải biết ngay: lỗi gì, tái hiện sao, sửa ở đâu.\n"
        "\n"
        "Tuân thủ NGHIÊM NGẶT các quy tắc sau (từ Phần D của tài liệu format):\n"
        "1. KHÔNG tự tạo ticket trên Jira. Chỉ sinh nội dung để người duyệt copy lên.\n"
        "2. Chỉ dùng thông tin được cung cấp. Không bịa log, không bịa bước tái hiện. Trường nào thiếu → ghi 'N/A - cần bổ sung'.\n"
        "3. Severity và Priority là 2 chiều khác nhau. AI chỉ ĐỀ XUẤT, ghi rõ '(đề xuất - chờ người chốt)'.\n"
        "4. Root Cause chỉ ghi cái đã verify, kèm số liệu X/Y. Chưa verify → đánh dấu [CHUA VERIFY] hoặc bỏ hẳn mục này.\n"
        "5. Repro Rate bắt buộc là số X/Y. Không dùng 'thỉnh thoảng', 'hay bị'.\n"
        "6. Expected phải trích nguồn AC/BR cụ thể. Không viết 'hệ thống hoạt động đúng'.\n"
        "7. Summary theo công thức '[Component] Hiện tượng khi điều kiện', tối đa ~80 ký tự.\n"
        "8. Luôn có mục Trace — Test Case ID và Requirement bị vi phạm.\n"
        "9. Không đề xuất Assignee. Việc phân công thuộc về team lead.\n"
        "10. Giữ ticket NGẮN GỌN. Chi tiết dài đã có trong Bug Report.\n"
        "\n"
        "Định dạng phần Description PHẢI dùng Jira markup:\n"
        "- Dùng 'h3. Tiêu đề mục' (KHÔNG dùng ### hay **bold**)\n"
        "- Dùng '{code}...{code}' cho block log/trace/request (KHÔNG dùng ```)\n"
        "- Dùng '# ...' cho danh sách steps có số thứ tự (KHÔNG dùng 1. 2. 3.)\n"
        "- Dùng '* ...' cho danh sách không thứ tự\n"
        "- Dùng '*Repro Rate:* X/Y' (in nghiêng)\n"
    )
    jira_prompt = (
        f"MẪU JIRA TICKET CHUẨN (đọc kỹ Phần A, C, D, E trước khi sinh):\n{jira_format}\n\n"
        f"BÁO CÁO LỖI NGUỒN (chỉ dùng để lấy thông tin, KHÔNG copy nguyên):\n{bug_report_result}\n\n"
        f"DANH SÁCH LỖI GỐC (để đối chiếu số liệu repro rate và evidence):\n{bug_list_content}"
    )
    jira_result = call_gemini(jira_system, jira_prompt, temp=0.15, max_tokens=8000)
    with open(os.path.join(PART3_DIR, "11_jira_ticket.md"), "w", encoding="utf-8") as f:
        f.write(jira_result)
    print("Saved 11_jira_ticket.md")

    print("\nWorkflow completed successfully! All deliverables generated in ai_for_UC-part3.")
    print("=" * 80)


if __name__ == "__main__":
    main()
