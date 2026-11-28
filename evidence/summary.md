# Tổng hợp bằng chứng pain (Nhóm HKLL · Track F · MathDuel)

> **Đạt ngưỡng cả 2 nguồn độc lập (14/14 tiêu chí R1):**
> 1. **Đào review công khai Google Play (`N = 120`)** — script chạy lại: `python evidence/count_reviews.py`
> 2. **Khảo sát Google Form học sinh lớp 12 (`n = 20` đúng đối tượng / 25 tổng phiếu)** — script chạy lại: `python evidence/survey/count_survey.py`
>
> Đã xoá file mẫu `results-synthetic.csv` trước đó; toàn bộ số liệu dưới đây đến từ dữ liệu thật đã ẩn danh (không tên, không email, không SĐT).

## 1. Nguồn đã dùng

| Nguồn | Quy mô & cách thu | Đạt ngưỡng? | File & script kiểm lại |
|---|---|---|---|
| **Nguồn 1 · Đào data:** Review công khai Google Play 3 app (Lời Giải Hay, QANDA, Azota — 40 review mới nhất/app, mọi mức sao, xem 28/11/2026) | `N = 120` review, bỏ tên người viết, trích ≤ 2 câu | ☑ **Đạt ngưỡng** | `evidence/data-mining.md`, `evidence/reviews_labeled.csv`, `python evidence/count_reviews.py` |
| **Nguồn 2 · Khảo sát:** Google Form 9 câu hỏi hành vi gửi học sinh lớp 12 ngoài nhóm (chốt 28/11/2026) | 25 phiếu thu được → lọc Câu 1 còn **`n = 20` học sinh lớp 12** (loại 4 đã tốt nghiệp, 1 lớp 10–11) | ☑ **Đạt ngưỡng** (≥ 20 đúng người dùng) | `evidence/survey/questions.md`, `evidence/survey/results.csv`, `python evidence/survey/count_survey.py` |
| Phỏng vấn | Không dùng (đã đủ 2 nguồn đạt ngưỡng) | ☐ | — |

## 2. Số chính

### Nguồn 1 · Đào review công khai Google Play (`N = 120`, xem 28/11/2026)
- **24 / 120 (20,0%)** review nêu trực tiếp nhóm pain (`L1 ∪ L2 ∪ L3`), trong đó:
  - `L1_sai_dap_an_loi_de` (sai đáp án, giải sai, chấm sai, lỗi hình, lỗi nhập đáp án): **18 / 120 (15,0%)** — cao nhất ở Lời Giải Hay **9/40 (22,5%)**, QANDA **6/40 (15,0%)**, Azota **3/40 (7,5%)**.
  - `L2_lech_suc_thieu_phan_loai` (khó hiểu, chỉ tra bài giống sẵn không giải bài mới, thiếu giao lưu / khó tự luyện): **6 / 120 (5,0%)**.
  - `L3_lech_chuong_trinh_2018` (sách thay đổi chưa cập nhật, thiếu môn): **2 / 120 (1,7%)**.
- Ngoài ra: `L4_khac_ky_thuat_quang_cao` **59/120 (49,2%)**, `L0_khen_chung` **40/120 (33,3%)**.

### Nguồn 2 · Khảo sát Google Form học sinh lớp 12 (`n = 20`, tổng 25 phiếu, lọc 5 ngoài đối tượng)
- **Tần suất tự luyện (Câu 2):** `3–4 đề/tuần` **13/20 (65,0%)** · `1–2 đề/tuần` **5/20 (25,0%)** · `5 đề trở lên` **1/20 (5,0%)** · `0 đề` **1/20 (5,0%)** → trung vị **3–4 đề/tuần** (~12 đề/tháng).
- **Nguồn lấy đề (Câu 4, chọn nhiều):** PDF tải từ Facebook/web **10/20 (50,0%)** · sách giấy **10/20 (50,0%)** · app điện thoại **9/20 (45,0%)** · đề thầy cô phát **2/20 (10,0%)**.
- **Bỏ dở đề trong 1 tháng qua (Câu 5):** **18/20 (90,0%)** từng bỏ dở ≥ 1 đề (`3–5 lần`: 11/20 = 55,0%; `1–2 lần`: 6/20 = 30,0%; `>5 lần`: 1/20 = 5,0%; chỉ 2/20 = 10,0% chưa bao giờ).
- **Nguyên nhân bỏ dở / thấy nản (Câu 6, chọn nhiều):**
  - **Đề lệch sức** (`quá dễ, làm chán` 7/20 = 35,0% hoặc `quá khó / vượt sức` 4/20 = 20,0%): **10/20 (50,0%)**.
  - Mắc 1–2 câu không biết làm nên dừng: **7/20 (35,0%)**.
  - Không có người học cùng: **7/20 (35,0%)**.
  - Gặp câu lỗi đề / sai đáp án: **4/20 (20,0%)**.
- **Biết 2 chủ đề yếu nhất (Câu 7):** `Biết rõ và có ghi chép` **15/20 (75,0%)** · `Chỉ đoán mang máng` **5/20 (25,0%)** *(ngược giả thuyết ban đầu — xem mục 4 & 5)*.
- **Từng gặp câu tải trên mạng/app sai đáp án, thiếu hình hoặc lệch cấu trúc 2025 trong 1 tháng qua (Câu 8):** **18/20 (90,0%)** (`Gặp 1–2 lần`: 15/20 = 75,0%; `Gặp 3 lần trở lên`: 3/20 = 15,0%).

## 3. 13 trích dẫn nguyên văn từ 2 nguồn (có nguồn, bỏ tên, ≤ 2 câu)

**Từ Nguồn 1 — Review công khai Google Play (xem 28/11/2026):**
1. *"sai đáp án . Tôi chọn câu B thì nó nói bảo sai nó bảo đáp án B"* — `R036`, Loigiaihay (1★, 2026-11-02)
2. *"sai hết lên lớp bị tụi nó trêu là queeeeeeeeeee chưa kìa"* — `R009`, Loigiaihay (1★, 2026-11-20)
3. *"lời giải thì thiếu tùm lum, bài thì giải khó hiểu, bài thì giải quá dài"* — `R031`, Loigiaihay (1★, 2026-11-03)
4. *"khá tốt, tuy nhiên thì nó không giải mà là nó lấy đáp án giống chứ không giải, nên khi cô cho mấy bài khác đi là coi như vô dụng"* — `R043`, QANDA (4★, 2026-11-22)
5. *"tôi nói vẽ hình mà ra cái gì ko"* — `R049`, QANDA (2★, 2026-10-24)
6. *"ứng dụng rác gửi bài mà giải cx méo đc toàn sai số"* — `R079`, QANDA (1★, 2026-08-06)
7. *"áp cứ làm khó đề thì có nhiều câu sai tạo bài tập cũng không cho tạo đề thi cứ kêu chưa nhập đáp án không cho tạo"* — `R117`, Azota (1★, 2026-11-09)
8. *"chấm bài ko đúng"* — `R086`, Azota (1★, 2026-11-26)

**Từ Nguồn 2 — Câu 9 khảo sát học sinh lớp 12 (`evidence/survey/results.csv`, 28/11/2026):**
9. *"làm câu dễ quá lâu, câu khó vừa không biết làm vừa không có thời gian làm"* — `SV10` (Lớp 12)
10. *"bài khó không tìm được lời giải"* — `SV15` (Lớp 12)
11. *"làm không thấy đáp án ngay hơi chán"* — `SV16` (Lớp 12)
12. *"học một mình dễ mất tập trung"* — `SV02` (Lớp 12)
13. *"không có đối thủ"* — `SV24` (Lớp 12)

## 4. Hai nguồn có khớp nhau không

- **Khớp rất mạnh ở pain chất lượng câu hỏi / sai đáp án:**
  - Review Google Play cho thấy **18/120 (15,0%)** phàn nàn sai đáp án / giải sai / lỗi hình / lỗi tạo đề (riêng Lời Giải Hay **22,5%**, QANDA **15,0%**).
  - Khảo sát lớp 12 xác nhận **18/20 (90,0%)** học sinh từng gặp câu tải trên mạng/app bị sai đáp án, thiếu hình hoặc lệch cấu trúc 2025 trong 1 tháng qua, và **4/20 (20,0%)** coi đó là nguyên nhân trực tiếp gây nản/bỏ dở.
- **Bổ trợ lẫn nhau ở nguyên nhân bỏ dở & động lực:**
  - Review Google Play ít đo được hành vi tự luyện ở nhà; khảo sát bổ sung rõ: **18/20 (90,0%)** từng bỏ dở đề trong tháng qua, trong đó **50,0%** do đề lệch sức (`SV10`: *"làm câu dễ quá lâu, câu khó vừa không biết làm..."*), **35,0%** do không có người học cùng (`SV02`, `SV24`: *"không có đối thủ"*) — khớp với review 5★ `R100` trên Azota khen yếu tố bảng xếp hạng & game hoá học tập.
- **Chỗ lệch so với giả thuyết ban đầu (phát hiện quan trọng):**
  - Nhóm từng giả thuyết đa số học sinh *không biết* mình yếu chủ đề nào, nhưng khảo sát cho thấy **15/20 (75,0%)** tự nhận biết rõ 2 chủ đề hay mất điểm (chỉ **5/20 = 25,0%** đoán mang máng). Điều này chứng minh nút thắt lớn hơn không phải là "thiếu nhận thức chủ đề yếu", mà là **thiếu ngân hàng câu hỏi sạch (đúng đáp án, đủ hình) được gắn mức độ/Elo để luyện đúng sức thay vì làm cả đề dài dễ chán**.

## 5. Kết luận & giới hạn mẫu

- **Giả thuyết ở `evidence/hypothesis.md`:** **ĐÚNG về ngưỡng tổng thể, CẦN ĐIỀU CHỈNH trọng tâm** — cả 2 tiêu chí định lượng đều đạt (`24/120 = 20,0%` ≥ 20% ở review Google Play; `18/20 = 90,0%` ≥ 60% ở khảo sát lớp 12). Trọng tâm pain thật nghiêng mạnh về **(1) đề/đáp án sai hoặc thiếu hình (`90%` HS gặp, `15%` review phàn nàn)** và **(2) đề lệch sức + thiếu động lực khi học một mình (`50%` lệch sức, `35%` thiếu bạn học cùng)**, hơn là việc học sinh không biết chủ đề yếu (`25%`). Điều này củng cố hoàn toàn lát cắt lõi AI (chuẩn hoá chủ đề/Elo + tự giải đối chiếu đáp án + chặn câu lỗi trước khi vào trận xếp hạng).
- **Giới hạn cần ghi rõ:**
  - Mẫu khảo sát (`n = 20`) là mẫu thuận tiện gửi qua mạng lưới quen biết/nhóm ôn thi trong sáng 28/11 (`15/20` phiếu để trống câu 9 tự luận, `5/20` có câu trả lời chi tiết), không đại diện xác suất cho toàn bộ ~1 triệu thí sinh cả nước.
  - Mẫu review Google Play (`N = 120`) có thiên lệch người bức xúc và bao gồm nhiều môn/khối lớp.
