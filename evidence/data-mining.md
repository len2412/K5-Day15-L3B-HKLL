# Đào data — review công khai các app học tập / luyện đề trên Google Play

> Điền ở guide bước 1.2 (Track F: đào review công khai). Đạt ngưỡng R1: **N = 120 review**, có `x/N` và `%`, script đếm chạy lại được (`python evidence/count_reviews.py`), kèm 8 trích dẫn nguyên văn bỏ tên người viết.
> **Luật dùng dữ liệu:** không lưu tên người viết review, trích tối đa 2 câu mỗi review, ghi link nguồn và ngày xem (`28/11/2026`).

---

## 1. Cách đếm — quy ước chọn mẫu & nhãn

- **Data dùng (ngày xem: `28/11/2026`):** 40 review **mới nhất, mọi mức sao** (1–5 sao, không lọc riêng 1–3 sao) của 3 ứng dụng hỗ trợ giải bài tập / luyện đề phổ biến nhất với học sinh THPT Việt Nam trên Google Play (`hl=vi&gl=VN`):
  1. **Lời Giải Hay (`com.tp.loigiaihay`):** https://play.google.com/store/apps/details?id=com.tp.loigiaihay&hl=vi&gl=VN — 40 review mới nhất (`2026-10-29` → `2026-11-26`).
  2. **QANDA (`com.mathpresso.qanda`):** https://play.google.com/store/apps/details?id=com.mathpresso.qanda&hl=vi&gl=VN — 40 review mới nhất (`2026-08-06` → `2026-11-26`).
  3. **Azota (`azt.azt`):** https://play.google.com/store/apps/details?id=azt.azt&hl=vi&gl=VN — 40 review mới nhất (`2026-11-07` → `2026-11-27`).
- **Định nghĩa 5 nhãn (giữ tiêu chí chặt, không gộp phàn nàn bông đùa "ghét kiểm tra" vào `L2`):**
  - `L1_sai_dap_an_loi_de`: phàn nàn đề/đáp án sai, lời giải sai/thiếu/chấm sai, lỗi hình vẽ, không đúng đề bài, hoặc lỗi nhập đáp án khi tạo đề.
  - `L2_lech_suc_thieu_phan_loai`: phàn nàn lời giải khó hiểu/không chi tiết, app chỉ chép bài cũ giống sẵn không giải được bài mới, thiếu giao lưu bạn bè hoặc thiết kế chỉ cho giáo viên khiến học sinh khó tự luyện.
  - `L3_lech_chuong_trinh_2018`: phàn nàn sách/chương trình thay đổi chưa cập nhật hoặc thiếu môn.
  - `L4_khac_ky_thuat_quang_cao`: phàn nàn quảng cáo, lag, văng app, đòi nạp VIP, lỗi đăng nhập/nộp bài, hoặc phàn nàn chung/tâm lý ngại làm bài kiểm tra không nêu rõ lỗi nội dung.
  - `L0_khen_chung`: khen chung ("hay", "tốt", "hữu ích", 5 sao).
- **Mẫu số là gì:** `N = 120` = tổng số review đã đọc và gắn nhãn trong `evidence/reviews_labeled.csv` (bao gồm cả review khen `L0` và phàn nàn kỹ thuật/quảng cáo `L4`). Một review có thể gắn nhiều nhãn ngăn cách bằng `;`; dòng tổng pain đếm số review duy nhất thuộc `L1 ∪ L2 ∪ L3`.
- **Script kiểm lại:** chạy `python evidence/count_reviews.py` từ thư mục gốc repo để tái tạo đúng 100% bảng kết quả bên dưới từ `evidence/reviews_labeled.csv`.

---

## 2. Đọc trước, đếm sau

Đã đọc toàn bộ 120 review trước khi chốt nhãn. Các nhóm hành vi / phàn nàn nổi bật thực tế:
- **Sai đáp án / giải sai / lỗi hình / chấm sai là nỗi đau nội dung lớn nhất (`18/120 = 15,0%`):** tập trung rất mạnh ở app giải bài tập (**Lời Giải Hay 9/40 = 22,5%**, **QANDA 6/40 = 15,0%**) và xuất hiện cả ở nền tảng giao đề (**Azota 3/40 = 7,5%**, kể cả phản hồi từ phía người tạo đề gặp câu sai và lỗi nhập đáp án).
- **Quảng cáo & tường phí VIP chiếm tỉ trọng lớn (`L4 = 59/120 = 49,2%`):** đặc biệt trên Azota (`35/40` review 1 sao), trong đó có 9 review học sinh than chán/sợ mỗi lần bị bắt làm bài kiểm tra truyền thống, đối lập với 1 review 5 sao (`R100`) hào hứng vì có bảng xếp hạng và yếu tố game hoá khi học.
- **Khen chung (`L0 = 40/120 = 33,3%`):** chủ yếu ở Lời Giải Hay (`23/40` review 5 sao) và QANDA (`15/40` review 5 sao).

---

## 3. Kết quả (`python evidence/count_reviews.py`)

| Nhãn vấn đề | x / N | % | Ghi chú theo từng app |
|---|---:|---:|---|
| `L1_sai_dap_an_loi_de` | **18 / 120** | **15.0%** | Loigiaihay 9/40 (22.5%) · QANDA 6/40 (15.0%) · Azota 3/40 (7.5%) |
| `L2_lech_suc_thieu_phan_loai` | **6 / 120** | **5.0%** | Loigiaihay 3/40 · QANDA 1/40 · Azota 2/40 |
| `L3_lech_chuong_trinh_2018` | **2 / 120** | **1.7%** | Loigiaihay 1/40 (sách thay đổi) · QANDA 1/40 (thiếu môn) |
| **Tổng review liên quan pain (`L1` ∪ `L2` ∪ `L3`)** | **24 / 120** | **20.0%** | Loigiaihay 12/40 (30.0%) · QANDA 7/40 (17.5%) · Azota 5/40 (12.5%) |
| `L4_khac_ky_thuat_quang_cao` | 59 / 120 | 49.2% | Quảng cáo, lag, đòi VIP, lỗi nộp bài, phàn nàn chung |
| `L0_khen_chung` | 40 / 120 | 33.3% | Khen chung (gồm `R100` khen bảng xếp hạng & game hoá học tập) |

---

## 4. 8 ví dụ nguyên văn (bỏ tên người viết, ≤ 2 câu, ngày xem 28/11/2026)

1. `R036` (Loigiaihay · 1★ · 2026-11-02 · `L1`): *"sai đáp án . Tôi chọn câu B thì nó nói bảo sai nó bảo đáp án B"*
2. `R009` (Loigiaihay · 1★ · 2026-11-20 · `L1`): *"sai hết lên lớp bị tụi nó trêu là queeeeeeeeeee chưa kìa"*
3. `R031` (Loigiaihay · 1★ · 2026-11-03 · `L1; L2`): *"lời giải thì thiếu tùm lum, bài thì giải khó hiểu, bài thì giải quá dài"*
4. `R043` (QANDA · 4★ · 2026-11-22 · `L1; L2`): *"khá tốt, tuy nhiên thì nó không giải mà là nó lấy đáp án giống chứ không giải, nên khi cô cho mấy bài khác đi là coi như vô dụng"*
5. `R049` (QANDA · 2★ · 2026-10-24 · `L1`): *"tôi nói vẽ hình mà ra cái gì ko"*
6. `R079` (QANDA · 1★ · 2026-08-06 · `L1`): *"ứng dụng rác gửi bài mà giải cx méo đc toàn sai số"*
7. `R117` (Azota · 1★ · 2026-11-09 · `L1`): *"áp cứ làm khó đề thì có nhiều câu sai tạo bài tập cũng không cho tạo đề thi cứ kêu chưa nhập đáp án không cho tạo"*
8. `R086` (Azota · 1★ · 2026-11-26 · `L1`): *"chấm bài ko đúng"*

*(Tín hiệu bổ trợ về động lực luyện đề từ `R100` — Azota · 5★ · 2026-11-22: "đang học lại trúng luôn hạng 64,vui vãi còn có game chơi nữa,chơi đến mức lên top luôn".)*

---

## 5. Giới hạn của data

- **Thiên lệch chọn mẫu (selection bias):** người viết review trên Google Play thường nghiêng về nhóm đang bức xúc (đặc biệt Azota có 35/40 review 1 sao), nên tỉ lệ `20,0%` là tỉ lệ trên tập người viết review, không suy diễn thẳng thành `%` của toàn bộ học sinh lớp 12.
- **Phạm vi đối tượng:** review công khai không tách riêng lớp 12 hay riêng môn Toán (gồm cả học sinh THCS/THPT nhiều môn).
- **Thiếu số hành vi định lượng:** review cho biết người dùng **gặp lỗi gì** (đặc biệt lỗi sai đáp án/lời giải và khó hiểu/thiếu tương tác), nhưng không cho biết số đề tự luyện mỗi tuần hay thời gian mất mỗi lần.
- **Kiểm chứng chéo bằng:** Khảo sát Google Form ≥20 học sinh lớp 12 (`evidence/survey/questions.md`) — đang tiếp tục thu thập để đối chiếu trước CP4.
