# Reflection — Nguyễn Văn Lên

1. **Vai trò + phần mình làm:**
   Đội trưởng nhóm HKLL, phụ trách điều phối nộp đủ 4 checkpoint, cập nhật `TEAMS.md`, viết giả thuyết `evidence/hypothesis.md`, trực tiếp tạo và triển khai Google Form khảo sát 9 câu hỏi hành vi cho học sinh lớp 12 ngoài nhóm (`evidence/survey/questions.md`, `evidence/survey/results.csv` thu 25 phiếu → lọc Câu 1 còn `n = 20` lớp 12), tổng hợp đối chiếu 2 nguồn bằng chứng vào `evidence/summary.md` và cập nhật bảng Impact `spec.md §2` (commits `12a2bf1`, `6bb4c9f`, `f0e7b17`, `6635263`).

2. **AI hỗ trợ mình thế nào:**
   Mình dùng AI để rà bộ câu hỏi khảo sát tránh câu dẫn dắt theo nguyên tắc hỏi hành vi đã xảy ra, viết script đếm tự động `evidence/survey/count_survey.py` và rà lại cấu trúc repo theo rubric. Những chỗ phải tự kiểm và sửa lại output AI: ban đầu từng dùng AI tạo file thử nghiệm `results-synthetic.csv` để kiểm tra cách lọc và tính tổng hợp, nhưng sau khi rà lại luật không dùng dữ liệu giả lập làm bằng chứng pain, mình đã thu đủ 25 phiếu Google Form thật, ẩn danh sạch, xoá bỏ hoàn toàn `results-synthetic.csv` và chuẩn hoá nhánh `main` đưa toàn bộ nội dung `starter-repo/` ra đúng thư mục gốc theo yêu cầu BTC.

3. **Một câu thử trượt của nhóm và mình học được gì từ nó:**
   Câu **Q23** (cấp số cộng lớp 11 trong đề thi tốt nghiệp THPT 2025 mã 0101): ở Lượt 1 (`eval/run-1.csv`), câu này đạt vì kỳ vọng chốt ở CP2 là `flagged_for_review` (ngoài 6 chủ đề Toán 12); nhưng ở Lượt 2 (`eval/run-2.csv`), sau khi nhóm mở rộng khung sang Toán THPT 10–12, hệ thống duyệt `Q23` vào rank đúng chủ đề `DAY_SO_CAP_SO` nên bị tính trượt theo `expected` cũ. Mình học được rằng không bao giờ được sửa `expected` hay `metric_spec.yaml` sau CP2 để làm đẹp số — chấp nhận 1 câu trượt có giải thích rõ trong `eval/report.md` + `spec.md §10` và bổ sung câu mới `Q26–Q27` vừa trung thực vừa giúp nhìn rõ tác động của việc đổi phạm vi.
