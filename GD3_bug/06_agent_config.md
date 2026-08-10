# Cấu hình Agent — 06_agent_config.md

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
