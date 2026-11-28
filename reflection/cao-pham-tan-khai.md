# Reflection — Cao Phạm Tân Khải

1. **Vai trò + phần mình làm:**
   Thành viên phụ trách dữ liệu Toán THPT, bộ câu thử và định hướng tính năng bản chạy thử. Trực tiếp xây dựng khung chủ đề `data/curriculum_thpt.json`, `data/DATA_CARD.md`, số hoá và mở rộng bộ 27 câu thử `eval/benchmark.csv` (gồm 12 câu thật từ đề thi tốt nghiệp THPT 2025 mã 0101), kiểm thử thực tế trên đề THPT Ngô Sĩ Liên (cắt đúng 7/7 hình) và hoàn thiện luồng tách đề, giữ hình, PvP/tự luyện trên web demo (`codebase/exam_import.py`, `codebase/web.py`, `codebase/game.py`; commits `212c8c6`, `78c5942`, `a0026c4`, `ec929e5`, `b26042c`).

2. **AI hỗ trợ mình thế nào:**
   Mình dùng Claude, Codex và Antigravity để hỗ trợ chuyển chữ câu hỏi đề thi, dựng khung workflow 5 bước, viết code tách đề + cắt hình bằng PyMuPDF và dựng giao diện web demo. Những chỗ mình trực tiếp phát hiện lỗi và yêu cầu sửa lại output AI: khung Toán 12 ban đầu thiếu câu lớp 10–11 có thật trong đề tốt nghiệp THPT 2025 (cấp số cộng, lượng giác, lôgarit); bản tách đề ban đầu chỉ mô tả hình bằng chữ mà không giữ ảnh gốc và bị chép lặp ý a–d ở phần đúng/sai; và khi mở rộng code sang Toán 10–12 sau CP2, mình giữ nguyên không sửa `eval/metric_spec.yaml`, chuẩn `spec.md §7` và `expected` của `Q23` để tuân thủ đúng luật đánh giá.

3. **Một câu thử trượt của nhóm và mình học được gì từ nó:**
   Câu **Q07** (tích phân hàm ẩn $f(x) + f(2-x) = 3x^2 - 6x + 4$): ở Lượt 1 (`eval/run-1.csv`), AI gắn đúng mức `VD` (1500 Elo), nhưng sau khi thêm tiêu chí "đếm số bước lời giải ngắn nhất" cho Lượt 2 (`eval/run-2.csv`), AI coi phép đổi biến $x \to 2-x$ là 2–3 bước cùng chủ đề nên hạ xuống `TH` (1250 Elo) và bị trượt. Bài học rút ra là cải tiến prompt nhắm vào nhóm lỗi này (sửa được `Q01`, `Q10`) vẫn có thể gây thoái lui ở câu khác, vì vậy luôn phải chạy lại trọn bộ đánh giá, ghi nhận trung thực cả câu tệ đi trong `eval/report.md`, và về lâu dài cần có giáo viên kiểm chéo nhãn mức độ thay vì chỉ dựa vào nhãn tự gắn.
