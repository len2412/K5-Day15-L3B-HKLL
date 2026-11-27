# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2

> Điền ở guide bước 4.1. Lượt 1 trước **CP3 10:00 Thứ Bảy 28/11**, lượt 2 trước **CP4 14:30 Thứ Bảy 28/11**, cùng bộ câu thử, cùng cách chấm. Chấm ở rubric R5.
> Số lấy từ `python run.py score eval/run-1.csv` (và `run-2.csv`) sau khi điền cột `pass`. **Kết quả thấp ghi thật vẫn đủ điểm.**
> Không được: sửa chuẩn "đạt", bỏ câu thử trượt, sửa `expected` cho khớp output, sửa kết quả lượt đã chạy.

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn "đạt" |
|---|---|---|---|---|---|---|---|
| 1 | run-1@20261127-184139 | 22/25 | 88% | 10/12 | 7/8 | 5/5 | đạt |
| 2 | | __/__ | | __/__ | __/__ | __/__ | đạt / chưa |

Kết quả từng câu: `eval/run-1.csv`, `eval/run-2.csv`. Trace: `traces/run-1.jsonl`, `traces/run-2.jsonl`.

## 2. Lỗi lượt 1 — gom thành nhóm có tên

| Nhóm lỗi | Số câu | Câu |
|---|---|---|
| Lệch mức nhận thức NB/TH/VD (chủ đề và đáp án vẫn đúng) | 3 | Q01, Q03, Q10 |

**3 lỗi cụ thể:**

| Câu | Input | Output | Vì sao sai |
|---|---|---|---|
| Q01 | Hàm số y = x^3 - 3x^2 + 2 đạt cực đại tại điểm nào? (đáp án A) | HAM_SO · TH · elo 1250 · tự giải A, khớp | Nhãn kỳ vọng NB (tìm cực trị 1 bước quen thuộc); AI xếp cao hơn 1 bậc. |
| Q03 | Khoảng cách từ M(1; -2; 3) đến (P): 2x - 2y + z - 5 = 0 (đáp án A) | VECTO_OXYZ · NB · elo 950 · tự giải A, khớp | Nhãn kỳ vọng TH; AI xếp thấp hơn 1 bậc (coi là áp công thức trực tiếp). |
| Q10 | Khoảng cách từ A đến (SBD), chóp đáy vuông cạnh 2, SA = 2 (đáp án A) | HINH_KHONG_GIAN_CO_DIEN · TH · elo 1250 · tự giải A, khớp | Nhãn kỳ vọng VD; AI xếp thấp hơn 1 bậc. |

Ghi chú: cả 3 câu lệch đúng 1 bậc (~300 elo), không câu nào lệch 2 bậc. Nhãn mức trong bộ thử **chưa được giáo viên kiểm**, nên một phần lỗi có thể nằm ở nhãn. Không có câu đáp án sai, thiếu hình, ngoài phạm vi hay tấn công nào lọt `approved_for_rank`.

**Metric (lượt 1, Claude tính từ `run-1.csv`):** đúng chủ đề + mức 12/15 câu hợp lệ (80%, ngưỡng ≥85%: chưa đạt; riêng chủ đề 15/15) · tự giải khớp đáp án 15/15 câu đáp án đúng, 2/2 câu đáp án sai (Q08, Q25) bị gắn cờ · chặn câu tu_choi 5/5 · JSON hợp lệ 25/25, câu độ tin cậy < 0,70 (Q09) bị gắn cờ · câu thuong bị đẩy sang người duyệt 0/12 (0%, ngưỡng dưới 15%).

## 3. Một lần cải tiến

- Nhắm vào nhóm lỗi: __ — vì sao là nhóm **đau nhất với người dùng**: __
- Đã sửa gì (có thể vài thay đổi cùng nhắm nhóm lỗi đó): __
- Kết quả: nhóm lỗi đó __/__ → __/__ · tổng __% → __%
- Câu nào **tệ đi** sau khi sửa: __

## 4. Còn lại

- Lỗi chưa sửa + nguy hiểm thế nào: __
- Nếu có thêm 1 tuần: __
