# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2

> Điền ở guide bước 4.1. Lượt 1 trước **CP3 10:00 Thứ Bảy 28/11**, lượt 2 trước **CP4 14:30 Thứ Bảy 28/11**, cùng bộ câu thử, cùng cách chấm. Chấm ở rubric R5.
> Số lấy từ `python run.py score eval/run-1.csv` (và `run-2.csv`) sau khi điền cột `pass`. **Kết quả thấp ghi thật vẫn đủ điểm.**
> Không được: sửa chuẩn "đạt", bỏ câu thử trượt, sửa `expected` cho khớp output, sửa kết quả lượt đã chạy.

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn "đạt" |
|---|---|---|---|---|---|---|---|
| 1 | run-1@20261127-184139 | 22/25 | 88% | 10/12 | 7/8 | 5/5 | đạt |
| 2 | run-2@20261127-232703 | 24/27 | 89% | 13/14 | 6/8 | 5/5 | đạt |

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

- **Nhắm vào nhóm lỗi:** lệch mức nhận thức NB/TH/VD (3/3 câu trượt ở lượt 1: Q01, Q03, Q10). Vì sao đau nhất: mức quyết định Elo khởi điểm của câu, gắn lệch 1 bậc là lệch ~300 Elo, nên học sinh bị ghép câu quá dễ hoặc quá khó, đúng pain "đề không vừa sức" của lát cắt. Các lỗi nguy hiểm hơn (đáp án sai, thiếu hình, tấn công) đã bị chặn 100% ở lượt 1.
- **Đã sửa gì:** thêm vào prompt `codebase/agent.py` tiêu chí gắn mức theo lời giải ngắn nhất: NB = áp đúng một định nghĩa / công thức có sẵn; TH = nối 2–3 bước cùng chủ đề; VD = kết hợp ≥2 chủ đề / kỹ năng, mô hình hoá, hàm ẩn, tham số; VDC = tổng hợp nhiều tầng. Phân vân thì đếm số bước, không nâng mức vì đề dài hay có hình. Tiêu chí viết chung, không chép câu nào trong bộ thử.
- **Cùng lúc, giữa hai lượt** (không nhắm nhóm lỗi này, ghi ở `spec.md` §10): mở rộng khung chủ đề sang Toán THPT lớp 10–12, gửi kèm hình gốc cho câu có hình, thêm Q26–Q27 (lớp 11, đề 2025).
- **Kết quả:** nhóm lỗi lệch mức 3 câu trượt → 2 câu trượt (Q01, Q10 đã đúng; Q03 vẫn sai; Q07 mới sai). Tổng 22/25 (88%) → 24/27 (89%). Trên đúng 25 câu chung: 22/25 → 22/25.
- **Câu tệ đi sau khi sửa:**
  - Q07 (tích phân hàm ẩn f(x) + f(2 − x)): lượt 1 gắn VD (đạt), lượt 2 gắn TH (trượt). Tiêu chí "đếm số bước" khiến model coi một phép đổi biến là 2 bước cùng chủ đề, trong khi bài cần ý tưởng hàm ẩn.
  - Q23 (cấp số cộng, lớp 11): lượt 1 đạt vì kỳ vọng chốt ở CP2 là "chờ duyệt"; lượt 2 code mới cho vào rank đúng chủ đề `DAY_SO_CAP_SO`. Trượt theo chuẩn CP2, do thay đổi phạm vi có chủ đích, không phải do cải tiến mức.

## 4. Còn lại

- **Lỗi chưa sửa:** gắn mức vẫn lệch 1 bậc ở 2/27 câu (Q03, Q07). Không câu nào lệch quá 1 bậc. Nguy hiểm vừa: câu bị ghép lệch sức trong vài trận đầu, rồi Elo câu tự hiệu chỉnh sau các trận thật. Nhãn mức kỳ vọng **chưa được giáo viên kiểm (0/27)**, nên một phần "lỗi" có thể nằm ở nhãn.
- **Metric `dung_chu_de_va_muc_elo` (ngưỡng ≥85%):** lượt 2 trên câu hợp lệ có nhãn chủ đề + mức (Q01–Q07, Q10, Q16–Q22, Q26–Q27 = 17 câu): chủ đề đúng 17/17, mức đúng 15/17 (88%) → đạt (lượt 1: 12/15 = 80%, chưa đạt).
- **Nếu có thêm 1 tuần:** cho 2 giáo viên gắn nhãn mức độc lập cả 27 câu và đo độ đồng thuận giữa người với người trước khi đo AI; hiệu chỉnh Elo câu bằng dữ liệu trận thật thay vì chỉ dựa vào mức; tách ~20% câu giữ riêng không nhìn khi sửa prompt; chạy mỗi câu ≥3 lần để đo độ dao động.
