# Reflection — Lê Thị Ly

1. **Vai trò + phần mình làm:**
   Thành viên phụ trách kiến trúc giải pháp và phần mềm lõi AI: thiết kế sơ đồ workflow cố định 5 bước (`spec.md §4`), cài đặt 4 công cụ `@tool` (`codebase/tools.py`) và luồng kiểm duyệt + cổng chặn rủi ro cứng (`codebase/agent.py`), nối model thật `anthropic/claude-haiku-5.5` qua OpenRouter (`codebase/ai.py`), chạy đánh giá Lượt 1 (`eval/run-1.csv`, 22/25) → Lượt 2 (`eval/run-2.csv`, 24/27) và trực tiếp chấm chéo độc lập 5 output trong `eval/README.md` (khớp 5/5 với Hoàng Ngọc Hiệu).

2. **AI hỗ trợ mình thế nào:**
   Mình dùng coding agent (Claude / Antigravity) để hỗ trợ dựng khung hàm `@tool`, viết nhánh gọi OpenRouter chỉ dùng thư viện chuẩn `urllib` và hoàn thiện phần parse JSON output. Những chỗ phải trực tiếp kiểm và chỉnh sửa: xác nhận số token lấy từ đúng trường `usage` của phản hồi API thay vì ước lượng, thêm retry khi gặp lỗi mạng tạm thời, cài cổng chặn cứng bằng code Python ở Bước 1–2 (chặn thiếu hình, câu trùng `SEED-001`, prompt injection mà tốn 0 token model), và bổ sung quy tắc xử lý câu thiếu dữ kiện (`Q09`) để ở Lượt 2 model trả `answer_match: null` thay vì `true` như ở Lượt 1.

3. **Một câu thử trượt của nhóm và mình học được gì từ nó:**
   Câu **Q03** (tính khoảng cách từ điểm $M(1;-2;3)$ đến mặt phẳng $(P)$ trong Oxyz): câu này trượt ở cả Lượt 1 lẫn Lượt 2 vì model gắn mức `NB` (950 Elo) trong khi nhãn kỳ vọng là `TH` (1100–1400 Elo), dù chủ đề `VECTO_OXYZ` và kết quả tự giải `4/3 (A)` đều chính xác. Bài học lớn nhất với mình là những tiêu chí có độ mờ sư phạm như ranh giới NB–TH không thể giải quyết triệt để chỉ bằng sửa prompt; đó là lý do kiến trúc MathDuel tách rõ việc AI chỉ ước lượng **Elo khởi điểm** còn hệ thống sẽ tự hiệu chỉnh Elo câu hỏi (`K = 16`) dựa trên dữ liệu làm bài thật của học sinh.
