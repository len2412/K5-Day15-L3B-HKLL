# Tổng hợp bằng chứng pain (Nhóm HKLL · Track F · MathDuel)

> Cập nhật cho **CP3 (10:00 Thứ Bảy 28/11/2026)**: Nguồn 1 (**Đào review công khai Google Play**) đã **đạt ngưỡng R1** với **N = 120 review mới nhất (mọi mức sao)** của 3 app học tập/luyện đề lớn tại Việt Nam, có bảng gắn nhãn đầy đủ (`evidence/reviews_labeled.csv`), script đếm chạy lại được (`python evidence/count_reviews.py`) và 8 trích dẫn nguyên văn. Nguồn 2 (khảo sát Google Form học sinh lớp 12) đang tiếp tục thu thập để kiểm chứng chéo trước CP4.

## 1. Nguồn đã dùng

| Nguồn | Trạng thái CP3 | Đạt ngưỡng? | File |
|---|---|---|---|
| **Đào data:** Review công khai Google Play 3 app (Lời Giải Hay, QANDA, Azota — N = 120, mọi mức sao, xem 28/11/2026) | Hoàn tất gắn nhãn & chạy `count_reviews.py` | ☑ **Đạt ngưỡng** (x/N, %, script chạy lại được, 8 trích dẫn) | `evidence/data-mining.md`, `evidence/reviews_labeled.csv`, `evidence/count_reviews.py` |
| **Khảo sát:** Google Form học sinh lớp 12 (n ≥ 20, ngoài nhóm) | Đã chốt 9 câu hỏi hành vi; đang tiếp tục thu thập để kiểm chứng chéo | ☐ *(cập nhật trước CP4)* | `evidence/survey/questions.md` |
| Phỏng vấn (bổ sung nếu hẹn được ≥3 học sinh lớp 12) | Tuỳ chọn bổ sung | ☐ | `evidence/interviews/` |

## 2. Số chính

- **Đào review công khai Google Play (`N = 120`, 40 review mới nhất mỗi app, mọi mức sao, xem 28/11/2026):**
  - **24 / 120 (20,0%)** review nêu trực tiếp nhóm vấn đề pain (`L1 ∪ L2 ∪ L3`), trong đó:
    - `L1_sai_dap_an_loi_de` (sai đáp án, giải sai, chấm sai, hình lỗi, lỗi nhập đáp án): **18 / 120 (15,0%)** — cao nhất ở Lời Giải Hay **9/40 (22,5%)** và QANDA **6/40 (15,0%)**, Azota **3/40 (7,5%)**.
    - `L2_lech_suc_thieu_phan_loai` (khó hiểu, không chi tiết, chỉ chép đáp án giống sẵn không tự giải được bài mới, thiếu giao lưu bạn bè / khó tự luyện): **6 / 120 (5,0%)**.
    - `L3_lech_chuong_trinh_2018` (sách thay đổi chưa cập nhật, thiếu môn): **2 / 120 (1,7%)**.
  - Ngoài ra: `L4_khac_ky_thuat_quang_cao` **59 / 120 (49,2%)** (quảng cáo, lag, tường phí VIP, phàn nàn chung), `L0_khen_chung` **40 / 120 (33,3%)**.
  - Cách kiểm lại: chạy `python evidence/count_reviews.py`.
- **Khảo sát học sinh lớp 12:** *(chưa chốt số tại 10:00 CP3 — đang tiếp tục thu thập để kiểm chứng chéo trước CP4 14:30)*.

## 3. 8 trích dẫn nguyên văn (có nguồn, bỏ tên người viết, ≤ 2 câu, xem 28/11/2026)

1. *"sai đáp án . Tôi chọn câu B thì nó nói bảo sai nó bảo đáp án B"* — `R036`, Loigiaihay (1★, 2026-11-02)
2. *"sai hết lên lớp bị tụi nó trêu là queeeeeeeeeee chưa kìa"* — `R009`, Loigiaihay (1★, 2026-11-20)
3. *"lời giải thì thiếu tùm lum, bài thì giải khó hiểu, bài thì giải quá dài"* — `R031`, Loigiaihay (1★, 2026-11-03)
4. *"khá tốt, tuy nhiên thì nó không giải mà là nó lấy đáp án giống chứ không giải, nên khi cô cho mấy bài khác đi là coi như vô dụng"* — `R043`, QANDA (4★, 2026-11-22)
5. *"tôi nói vẽ hình mà ra cái gì ko"* — `R049`, QANDA (2★, 2026-10-24)
6. *"ứng dụng rác gửi bài mà giải cx méo đc toàn sai số"* — `R079`, QANDA (1★, 2026-08-06)
7. *"áp cứ làm khó đề thì có nhiều câu sai tạo bài tập cũng không cho tạo đề thi cứ kêu chưa nhập đáp án không cho tạo"* — `R117`, Azota (1★, 2026-11-09)
8. *"chấm bài ko đúng"* — `R086`, Azota (1★, 2026-11-26)

## 4. Các nguồn có khớp nhau không

- **Nguồn 1 (review Google Play, N = 120)** chỉ ra rất rõ pain **đáp án sai / giải sai / lỗi hình / thiếu kiểm duyệt câu hỏi (`18/120 = 15,0%`, riêng Lời Giải Hay `22,5%`)** và tình trạng app chỉ tra bài giống sẵn không tự giải được bài mới (`R043`), kèm phàn nàn tạo đề khó/lỗi nhập đáp án (`R117`). Điều này khớp trực tiếp với lõi kỹ thuật của MathDuel (workflow 5 bước: tự giải đối chiếu đáp án, giữ hình gốc, chặn câu sai đáp án sang giáo viên duyệt).
- **Nguồn 2 (khảo sát học sinh lớp 12):** đang tiếp tục thu thập để đo trực tiếp tần suất luyện đề / tuần và tỉ lệ bỏ dở đề do lệch sức (những con số mà review Google Play không đo được) — sẽ đối chiếu khớp/lệch trước CP4.

## 5. Kết luận

- **Giả thuyết ở `evidence/hypothesis.md`:** **ĐÚNG ở nhánh review công khai** — giả thuyết đặt ngưỡng `≥ 20%` review liên quan pain (`L1 ∪ L2 ∪ L3`), kết quả đo thật đạt **24/120 (20,0%)** ngay cả khi giữ tiêu chí gắn nhãn chặt (không gộp review bông đùa "ghét kiểm tra" vào `L2`). Đặc biệt nỗi đau **sai đáp án / lỗi đề / lỗi hình (`15,0%`)** nổi bật hơn dự đoán ban đầu, củng cố quyết định chọn lát cắt **chuẩn hoá & kiểm duyệt đáp án trước khi đưa vào trận xếp hạng**.
- **Điều vẫn chưa biết (cần kiểm trước CP4):** tần suất tự luyện đề / tháng, thời gian mất trung bình mỗi buổi và tỉ lệ học sinh lớp 12 bỏ dở đề vì lệch sức — đang kiểm bằng khảo sát học sinh lớp 12 (`evidence/survey/questions.md`).
