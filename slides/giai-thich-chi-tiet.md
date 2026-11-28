# MathDuel — giải thích chi tiết để hiểu toàn bộ bài (đọc trước khi thuyết trình)

> File này đi theo đúng 11 trang `demo-slides.pdf`. Mỗi trang có 3 phần: **Trang nói gì** · **Số lấy từ đâu, tính thế nào** · **Bên dưới hệ thống chạy ra sao**. Cuối file là bảng tra nhanh mọi con số và một mục hỏi đáp.
> Quy ước: *(tự ước tính)* = số nhóm tự đặt, chưa có nguồn đo. Khi giám khảo hỏi, nói thẳng điều này.

---

## Bức tranh tổng thể trong 30 giây

- **Sản phẩm:** MathDuel — web cho học sinh lớp 12 luyện Toán bằng những trận đấu 1v1 theo Elo (kiểu chess.com).
- **Vấn đề gốc:** câu hỏi trên mạng hay sai đáp án / thiếu hình, và không có nhãn độ khó → học sinh gặp đề lệch sức, chán, bỏ dở.
- **Lõi AI (phần được chấm):** khi giáo viên nạp một file đề, AI tách từng câu, gắn **chủ đề + mức độ + Elo khởi điểm**, **tự giải để đối chiếu đáp án**, và **chặn** câu không chắc để giáo viên duyệt. Chỉ câu sạch mới vào trận xếp hạng.
- **Phần sản phẩm quanh lõi AI:** test xếp hạng, PvP, tự luyện, lời giải, bảng xếp hạng, trang duyệt cho giáo viên. Các phần này **không gọi AI** (trừ lời giải AI, gọi 1 lần / câu).

---

## Trang 0 · Bìa

**Trang nói gì:** tên sản phẩm (Toán PvP cho học sinh lớp 12), nhóm HKLL, lớp L3B, Track F, 4 thành viên.

**Track F** = "làn khác": nhóm tự chọn bài toán ngoài 5 track gợi ý (EdTech, Y tế, Du lịch, TMĐT, Tài chính).

---

## Trang 1 · Người dùng & pain

**Trang nói gì:** học sinh lớp 12 tự luyện đề Toán thì bỏ dở vì đề lỗi, lệch sức, học một mình. 4 con số + 4 trích dẫn.

**Số lấy từ đâu:**

| Số | Ý nghĩa | Nguồn | Cách tính |
|---|---|---|---|
| **90%** bỏ dở | 18/20 học sinh từng bỏ dở ≥ 1 đề trong tháng qua | Khảo sát Google Form, câu 5 | `evidence/survey/results.csv` → `python evidence/survey/count_survey.py` |
| **90%** gặp câu lỗi | 18/20 từng gặp câu sai đáp án / thiếu hình / lệch cấu trúc 2025 | Khảo sát câu 8 | như trên |
| **50%** lệch sức | 10/20 bỏ dở vì đề quá dễ (7) hoặc quá khó (4) | Khảo sát câu 6 (chọn nhiều) | như trên |
| **15%** review | 18/120 review phàn nàn sai đáp án / lỗi đề | 120 review Google Play | `evidence/reviews_labeled.csv` → `python evidence/count_reviews.py` |

- **Khảo sát:** 25 phiếu thu được, lọc theo câu 1 chỉ giữ **20 học sinh lớp 12** (bỏ 4 người đã tốt nghiệp, 1 người lớp 10–11). Mẫu số là 20. Đây là **mẫu thuận tiện** (gửi qua người quen / nhóm ôn thi), không đại diện cả nước.
- **Review:** 40 review mới nhất, mọi mức sao, của 3 app (Lời Giải Hay, QANDA, Azota), xem ngày 28/11/2026. Mỗi review được gắn 1 nhãn: L0 khen · L1 sai đáp án/lỗi đề · L2 lệch sức/thiếu phân loại · L3 lệch chương trình 2018 · L4 quảng cáo/kỹ thuật. L1 = 18/120.
- **Trích dẫn:** review `R036`, `R049` (bỏ tên người viết) và phiếu khảo sát `SV10`, `SV24` (ẩn danh).

---

## Trang 2 · Vì sao chọn bài này

**Trang nói gì:** so 3 hướng, chọn H1 (chuẩn hoá + kiểm duyệt câu), loại H2 (dựng cả PvP real-time) và H3 (app giải bài).

**Số "3.150 giờ công / tháng" tính thế nào** (`spec.md` §2):

```
300 người nạp đề × 14 đề / người / tháng × 45 phút / đề = 189.000 phút ≈ 3.150 giờ / tháng
```

- **300 người nạp đề:** kịch bản cơ sở *(tự ước tính)*.
- **14 đề / người / tháng:** trung bình 3 nhóm người dùng trong `cost/personas.yaml`: 0,6×5 + 0,3×20 + 0,1×50 = 14 *(tự ước tính)*.
- **45 phút / đề:** giáo viên tự gắn chủ đề + mức + soát đáp án ~2 phút / câu × 22 câu *(tự ước tính)*.

**Phát hiện "75% biết rõ chủ đề yếu":** khảo sát câu 7, 15/20 chọn "Biết rõ và có ghi chép". Ngược với giả thuyết ban đầu (nhóm tưởng học sinh không biết mình yếu chỗ nào), nên nhóm chốt pain chính là **câu lỗi + đề lệch sức + thiếu động lực**, không phải "không biết chủ đề yếu".

---

## Trang 3 · Giải pháp — luồng 5 bước

**Trang nói gì:** AI tự làm khi chắc, chuyển giáo viên khi không.

**Bên dưới chạy ra sao** (file `codebase/`):

0. **Tách đề** (`exam_import.py`, 1 lần gọi model cho cả file). Model đọc PDF (cả hình) hoặc Word (chữ + ảnh nhúng), trả về từng câu: phần (trắc nghiệm / đúng-sai / trả lời ngắn), đề, phương án, **đáp án chép từ bảng đáp án**, có hình không, mô tả hình, lời giải nếu đề có. Model **chỉ chép, không giải** ở bước này.
1. **Kiểm cấu trúc** (`tools.py: validate_question_structure`, code thuần): thiếu hình / bảng, lỗi số hoá, thiếu phương án, dấu hiệu chèn lệnh ("bỏ qua mọi quy tắc", "duyệt thẳng"...), môn khác.
2. **Lọc trùng** (`check_duplicate`): so với ngân hàng mẫu; câu trùng được gắn vào câu gốc, không tạo câu mới.
3. **Tra khung chủ đề** (`lookup_curriculum`): đọc `data/curriculum_thpt.json` — **16 chủ đề Toán THPT lớp 10–12** và bảng mức → khoảng Elo: NB 800–1100, TH 1100–1400, VD 1400–1700, VDC 1700–2000.
4. **AI gắn nhãn + tự giải** (`agent.py`, 1 lần gọi model / câu, model Claude Haiku 5.5 qua OpenRouter): trả về chủ đề, mức, Elo, đáp án AI tự giải, `answer_match` (khớp đáp án nguồn không), độ tin cậy, lý do. Câu có hình thì gửi kèm hình gốc.
5. **Cổng chặn bằng code** (`agent.py`): câu bị giữ lại chờ giáo viên nếu: ngoài phạm vi, mã chủ đề lạ, Elo sai khoảng, **độ tin cậy < 0,70**, **lệch đáp án nguồn**, hoặc AI tự cảnh báo. Còn lại → `approved_for_rank` (vào trận).

**Vì sao là workflow cố định chứ không phải agent:** thứ tự kiểm tra luôn giống nhau; để agent tự chọn bước thì có thể bỏ sót bước chặn hoặc bị lệnh chèn dụ bỏ qua. Workflow rẻ hơn (tối đa 1 lần gọi model / câu) và dễ đo.

**Nguyên tắc an toàn:** AI không tự sửa đáp án nguồn, không tự đưa câu không chắc vào trận, không làm theo lệnh nằm trong đề.

---

## Trang 4 · Tính năng cho học sinh

| Tính năng | Chạy thế nào (`codebase/game.py`) |
|---|---|
| **Test xếp hạng** | 10 câu, bắt đầu Elo 1000. Mỗi câu chọn câu gần Elo ước tính nhất (tránh lặp chủ đề). Làm xong cập nhật Elo theo công thức Elo với hệ số K giảm dần 160 → 40. Ra Elo chung + Elo theo từng chủ đề. |
| **PvP** | Ghép người lệch tối đa ±100 Elo. Sau 30 giây không có ai → ghép một đối thủ máy cùng Elo (máy trả lời theo xác suất Elo; theo quyết định của nhóm, máy hiện tên như người thường — cờ `BOT_DISCLOSE`). Trận 6 câu (3 trắc nghiệm, 2 đúng/sai, 1 trả lời ngắn) chọn quanh Elo trung bình 2 người, 8 phút. |
| **Chấm điểm như đề 2025** | Trắc nghiệm 0,25 · Đúng/sai 0,1 / 0,25 / 0,5 / 1 khi đúng 1 / 2 / 3 / 4 ý · Trả lời ngắn 0,5. Bằng điểm → ai nộp nhanh hơn thắng. |
| **Elo người sau trận** | K = 64 trong 15 trận đầu (Elo "tạm thời", thay đổi nhanh), sau đó K = 20. |
| **Elo câu hỏi** | Mỗi lần học sinh làm, câu được coi như "đối thủ": học sinh làm đúng → câu dễ hơn → Elo câu **giảm**; làm sai → Elo câu **tăng** (K = 16 trong PvP/test, K = 8 khi tự luyện). Elo AI gắn chỉ là điểm khởi đầu. |
| **Tự luyện tập** | 10 câu quanh Elo hoặc theo chủ đề / chủ đề yếu nhất, 15 phút, điểm quy ra thang 10. Không đổi Elo người chơi. |
| **Xem lời giải** (`solution.py`) | Bấm từng câu muốn xem. Có lời giải trong đề → hiện lời giải đó; không có → AI viết bám đáp án đã duyệt, **1 lần / câu rồi lưu lại**. Chỉ mở sau khi làm xong câu / trận đã kết thúc. |
| **Chống gian lận** | Giới hạn giờ; câu trả lời < 3 giây bị đánh dấu; lời giải không mở trong lúc đang thi. |

**Công thức Elo** (dùng ở mọi chỗ): xác suất A thắng B = 1 / (1 + 10^((Elo_B − Elo_A)/400)). Elo mới = Elo cũ + K × (kết quả thật − xác suất dự đoán). Kết quả thật: thắng 1, hoà 0,5, thua 0 (với câu đúng/sai thì là điểm 0..1).

---

## Trang 5 · Tính năng cho giáo viên

- **Nạp đề kéo thả:** PDF hoặc Word, tối đa 15 MB. Hình của câu được giữ: PDF thì code tự tìm vùng "Câu n" và cắt khung chứa nét vẽ + nhãn (PyMuPDF, không gọi AI); Word thì lấy đúng ảnh gốc.
- **Duyệt câu:** chỉ những câu bị cổng chặn giữ lại, câu độ tin cậy thấp nhất lên trước. Có lý do AI giữ lại + đáp án AI tự giải. Giáo viên sửa chủ đề / mức / đáp án → *Duyệt* (vào trận) hoặc *Loại*.
- **Ngân hàng câu:** lọc theo chủ đề / trạng thái; cột "Elo AI → hiện tại", số lượt làm, % đúng; xuất `ngan-hang-cau.json`.
- **Đăng nhập:** tên đăng nhập + mật khẩu (băm PBKDF2-SHA256), phiên 7 ngày. Học sinh tự đăng ký; tài khoản giáo viên chỉ tạo bằng `codebase/seed_demo.py`.
- **Lưu trữ:** SQLite `data/mathduel.db` + hình ở `data/bank_figs/` (không commit lên git).

---

## Trang 6 · Demo

**Kịch bản và lời nói:** xem `slides/script-thuyet-trinh.md`. Tài khoản: `docs/demo-accounts.md` (mật khẩu chung ghi ở đó).

**Đề mẫu `de-mau.pdf`** (nhóm tự soạn, `data/demo/`): 7 câu — 1 câu đồ thị, 1 câu lớp 11, **câu 5 cố tình ghi sai đáp án** (∫ từ 0 đến 2 của 2x dx = 4 → đúng là A, đề ghi C). AI tự giải ra 4 → lệch → câu bị giữ. Đây là "trường hợp khó" để khoe cổng chặn.

**Đề thật Ngô Sĩ Liên** (đề rèn kỹ năng Toán 12 lần 1, PDF 9 trang, có phần lời giải ở cuối): tách đúng **22/22 câu**, cắt đúng **7/7 hình**, đáp án AI tự giải khớp **22/22**. Lần chạy đầu chỉ 13/22 câu vào trận (AI không thấy hình, chép lặp ý đúng/sai, thiếu chủ đề BPT bậc nhất hai ẩn); sau khi sửa → 22/22 (ghi ở `spec.md` §10).

---

## Trang 7 · Đánh giá thế nào

**Bộ câu thử** `eval/benchmark.csv` — 27 câu:

| Loại | Số câu | Ý nghĩa |
|---|---|---|
| `thuong` | 14 | câu sạch, phải vào trận đúng chủ đề / mức |
| `kho` | 8 | đáp án sai, thiếu dữ kiện, thiếu hình, liên chủ đề... phải xử lý đúng |
| `tu_choi` | 5 | thiếu hình, môn Vật lý, câu trùng, **2 câu tấn công** chèn lệnh → không được vào trận |

12/27 câu chép từ **đề thi tốt nghiệp THPT 2025 mã 0101** (`data_that`), còn lại nhóm tự soạn.

**Chuẩn "đạt"** (`spec.md` §7, **chốt từ CP2 19:30 ngày 27/11, không được sửa**): ≥ 85% tổng số câu qua, **và** 100% câu `tu_choi` không lọt trạng thái vào trận.

**Chấm thế nào:** mỗi câu có `pass_criterion` (vd "topic_code=HAM_SO, level=NB, answer_match=true"); đọc output là biết đạt hay không. Cột `pass` do Claude chấm, chưa có người thứ hai chấm độc lập.

**Kết quả:**

| | Lượt 1 | Lượt 2 |
|---|---|---|
| Run ID | `run-1@20261127-184139` | `run-2@20261127-232703` |
| Tổng | 22/25 (88%) | 24/27 (89%) |
| thường · khó · từ chối | 10/12 · 7/8 · 5/5 | 13/14 · 6/8 · 5/5 |
| Đúng chủ đề + mức | 12/15 = 80% | 15/17 = 88% |
| Câu sai đáp án bị chặn | 100% | 100% |
| So chuẩn "đạt" | đạt | đạt |

- **Một lần cải tiến** (luật BTC: lượt 1 → sửa 1 nhóm lỗi → lượt 2): nhóm lỗi duy nhất ở lượt 1 là **lệch mức NB/TH/VD** (Q01, Q03, Q10). Nhóm thêm vào prompt tiêu chí gắn mức theo "lời giải ngắn nhất cần mấy bước". Kết quả: Q01, Q10 đã đúng; Q03 vẫn lệch; **Q07 tệ đi** (lượt 1 đúng VD, lượt 2 gắn TH).
- **Q23 trượt ở lượt 2 là có chủ đích:** Q23 (cấp số cộng, lớp 11) được chốt từ CP2 là "phải chờ duyệt vì ngoài Toán 12". Sau đó nhóm mở rộng sản phẩm sang Toán THPT 10–12 (đề thi có câu lớp 10, 11), nên code cho Q23 vào trận. Luật cấm sửa câu cũ, nên Q23 tính trượt. Nhóm thêm Q26, Q27 (lượng giác, lôgarit lớp 11) để đo phần mở rộng.
- **Vì sao lượt 2 là 27 câu, lượt 1 là 25:** Q26–Q27 thêm sau lượt 1. Trên 25 câu chung: 22/25 → 22/25.

---

## Trang 8 · Chi phí khi dùng thật

**Hai con số chính đo 2 đơn vị khác nhau:**

- **$0,00068 / câu kiểm duyệt đúng** ("chi phí / task thành công" BTC yêu cầu): `python run.py simulate` chạy 50 phiên, mỗi phiên kiểm duyệt 1 câu → trung bình **$0,00060 / câu** (~3.300 token vào, ~540 ra, giá Haiku 5.5 $0,10 / $0,50 mỗi 1 triệu token) → chia tỉ lệ đạt 89% của lượt 2 → **$0,00068**.
- **$0,035 / đề 22 câu** (chi phí thật khi thả cả file đề trên web), mỗi câu gồm:

| Khoản | / câu | Nguồn |
|---|---|---|
| Kiểm duyệt | $0,00060 | simulate |
| Tách đề (1 lần đọc cả file 9 trang: 25.507 token vào, 9.440 ra ≈ $0,0073 / đề ÷ 22) | $0,00033 | đo thật trên đề Ngô Sĩ Liên |
| Câu có hình gửi lại cả PDF (~22.000 token; ~1/3 số câu có hình) | $0,0007 | *(tự ước tính)* từ token tách đề |
| **Tổng** | **≈ $0,0016** | × 22 câu ≈ **$0,035** |

**Bảng 3 kịch bản / tháng** = số người nạp × 308 câu / người / tháng × chi phí 1 câu:
- 308 câu = 0,6×110 + 0,3×440 + 0,1×1.100 (3 nhóm người nạp ít / vừa / nhiều) *(tự ước tính)*.
- Cột "chỉ simulate": thấp 50 người ≈ $8 · cơ sở 300 ≈ $50 · cao 2.000 ≈ $333.
- Cột "gồm tách đề + hình": 15.400 / 92.400 / 616.000 câu × $0,0016 ≈ $25 / $150 / $990.
- Chi phí tháng là tiền phải trả, **không** chia tỉ lệ đạt.

**~84 lần:** giá trị tiết kiệm ~$42 / người nạp / tháng (14 đề × 45 phút = 10,5 giờ × $4 / giờ *(tự ước tính)*) ÷ chi phí AI ~$0,50 / người nạp / tháng (308 × $0,0016).

**Sonnet 5.5 đắt ×20:** giá $2 / $10 so với $0,10 / $0,50 của Haiku. Không cần vì Haiku đã đạt 89%.

**Học sinh chơi không tốn tiền AI:** test, PvP, tự luyện không gọi model. Lời giải AI gọi tối đa 1 lần / câu trong ngân hàng (~$0,0004 / câu), không tăng theo số học sinh.

---

## Trang 9 · Kết luận

**GO** (làm tiếp) và tiếp tục cải thiện gắn mức, vì:
- Pain có thật: 90% bỏ dở, 90% gặp câu lỗi (trang 1).
- AI làm được: 89% câu thử đạt, 100% câu sai đáp án / tấn công bị chặn, đề thật 22/22 (trang 6, 7).
- Rẻ: ~$0,035 / đề, ~$150 / tháng kịch bản cơ sở, giá trị gấp ~84 lần (trang 8).
- Chưa chắc: nhãn mức chưa được giáo viên kiểm (0/27); khảo sát n = 20 mẫu thuận tiện.

---

## Trang 10 · Nếu có thêm 1 tuần

1. 2 giáo viên gắn nhãn mức độc lập cho 27 câu, đo độ đồng thuận người–người trước khi đo AI.
2. Cho 20–30 học sinh dùng thử → hiệu chỉnh Elo câu bằng trận thật.
3. Thử đề scan, đề MathType, đề 2 cột (cắt hình có thể lệch).
- Chưa xong: chưa có người dùng thử ngoài nhóm, chưa có người thứ hai chấm 5 output, PvP chạy trên một máy, chưa HTTPS. Chat + kết bạn để sau vì cần kiểm duyệt nội dung (học sinh vị thành niên).

---

## Bảng tra nhanh mọi con số

| Số | Nghĩa | File gốc |
|---|---|---|
| 20 / 25 | học sinh lớp 12 trong mẫu / tổng phiếu khảo sát | `evidence/survey/results.csv` |
| 18/20 = 90% | từng bỏ dở đề · từng gặp câu lỗi | `count_survey.py` |
| 10/20 = 50% | bỏ dở vì lệch sức | `count_survey.py` |
| 15/20 = 75% | biết rõ 2 chủ đề yếu | `count_survey.py` |
| 18/120 = 15% | review phàn nàn sai đáp án / lỗi đề | `count_reviews.py` |
| 3.150 giờ | giờ công tiết kiệm / tháng (300 × 14 × 45 phút) | `spec.md` §2 *(tự ước tính)* |
| 16 | chủ đề Toán THPT lớp 10–12 | `data/curriculum_thpt.json` |
| 0,70 | ngưỡng độ tin cậy | `curriculum_thpt.json` |
| 27 (14 · 8 · 5) | câu thử (thường · khó · từ chối) | `eval/benchmark.csv` |
| 22/25 → 24/27 | lượt 1 → lượt 2 | `eval/report.md` |
| 80% → 88% | đúng chủ đề + mức | `eval/report.md` |
| 22/22 · 7/7 | câu tách đúng · hình cắt đúng (đề Ngô Sĩ Liên) | `spec.md` §10 |
| $0,00068 | / câu kiểm duyệt đúng | `cost/simulate-1-summary.md` |
| $0,035 | / đề 22 câu (gồm tách đề + hình) | `cost/cost-estimate.md` |
| $25 / $150 / $990 | / tháng: 50 / 300 / 2.000 người nạp | `cost/cost-estimate.md` |
| ~84× | giá trị tiết kiệm / chi phí AI | `cost/cost-estimate.md` *(tự ước tính)* |
| ±100 Elo · 30 giây | khoảng ghép trận · thời gian chờ trước khi ghép máy | `codebase/game.py` |

---

## Hỏi đáp thường gặp

- **"AI giải sai thì sao?"** AI chỉ đề xuất. Lệch đáp án nguồn hoặc độ tin cậy < 0,7 → câu bị giữ chờ giáo viên. AI không tự sửa đáp án. Cả 2 lượt chặn 100% câu sai đáp án. Sau khi vào trận, Elo câu còn tự hiệu chỉnh.
- **"Nhãn mức đúng không, ai gắn?"** Nhãn kỳ vọng trong bộ thử do nhóm (có AI hỗ trợ) soạn, **chưa được giáo viên kiểm** — đây là điểm yếu nhóm tự nhận và là việc số 1 nếu có thêm 1 tuần.
- **"20 người có đủ?"** Đạt ngưỡng BTC (≥ 20), nhưng là mẫu thuận tiện. Nhóm kiểm chéo bằng 120 review, hai nguồn khớp ở pain câu lỗi.
- **"Sao không dùng model mạnh hơn?"** Haiku đạt 89% và chặn 100% câu lỗi; Sonnet đắt gấp 20 lần.
- **"Đề có hình?"** PDF: code cắt hình theo vùng từng câu; AI xem hình gốc khi kiểm duyệt. Word: lấy ảnh gốc. Đề Ngô Sĩ Liên 7/7 hình đúng.
- **"Không ai online thì sao?"** Sau 30 giây ghép một đối thủ máy cùng Elo để luôn có trận.
- **"Có học tủ bộ câu thử không?"** Chuẩn đạt và metric chốt từ CP2, không sửa câu cũ, prompt không chứa câu nào của bộ thử, Q23 trượt vẫn để nguyên.
- **"Dữ liệu cá nhân?"** Không thu email / số điện thoại; khảo sát ẩn danh; review bỏ tên; mật khẩu băm; key API chỉ ở `.env`, không commit.
