# BÁO CÁO BÀI HỌC KINH NGHIỆM — 16_lessons_learned.md

## 1. Đánh giá về sự khác biệt giữa Agent và Linear Workflow
- **Agent** (ví dụ ở GĐ3): Rất mạnh trong việc phân tích các vấn đề phức tạp, đa chiều, có khả năng tự suy luận, đề xuất nhiều giả thuyết và xây dựng kế hoạch kiểm chứng linh hoạt. Tuy nhiên, tính ngẫu nhiên cao, khó kiểm soát định dạng chính xác 100% nếu không cấu hình prompt cực kỳ chi tiết.
- **Linear Workflow** (ví dụ ở GĐ4): Phù hợp nhất cho các tác vụ mang tính cấu trúc, yêu cầu độ chính xác cao về số liệu. Việc đi theo luồng tuyến tính qua từng node giúp kiểm soát chặt chẽ dữ liệu đầu vào và đầu ra, loại bỏ hiện tượng bịa số (hallucination).

## 2. Bài học rút ra khi tích hợp AI vào quy trình Test
- **Ràng buộc dữ liệu số**: Tuyệt đối không cho phép mô hình ngôn ngữ lớn (LLM) tự ý tính toán hoặc tự ý viết các con số thống kê quan trọng. Các con số này phải được giữ dưới dạng biến lập trình và tự động điền vào các placeholder sau khi LLM đã tạo xong phần nhận xét định tính.
- **Tận dụng tối đa tham số Temperature**: Nên đặt temperature ở mức thấp (0.1 - 0.3) đối với các tác vụ viết báo cáo kỹ thuật để đảm bảo tính ổn định và văn phong chuyên nghiệp qua các lần chạy khác nhau.
- **Xác minh chéo**: Luôn có một node độc lập (hoặc viết script kiểm tra) để đối chiếu chéo số liệu giữa các tệp đầu ra khác nhau để phát hiện sớm các điểm bất nhất quán trước khi bàn giao.
