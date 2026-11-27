# Canvas — HKLL · Track F

> Điền ở guide bước 1.4. CP1 17:00 Thứ Sáu 27/11: nộp bản đầu, đủ 7 dòng.
> CP2 19:30 Thứ Sáu 27/11: cập nhật (lát cắt đã chốt, nguồn bằng chứng đang triển khai, tên thành viên thật) và điền dòng "Đã đổi gì so với CP1".
> Track F: thẻ đề của nhóm nằm ngay dưới bảng này.

| # | Dòng | Nhóm điền |
|---|---|---|
| 1 | Track + lát cắt dự kiến | Track F (Làn khác) · MathDuel — web đấu 1v1 luyện đề Toán THPT theo Elo; lát cắt đã chốt: chuẩn hoá & kiểm duyệt câu hỏi Toán THPT (kiểm cấu trúc/trùng → gắn chủ đề + mức NB/TH/VD/VDC + Elo khởi điểm → AI tự giải đối chiếu đáp án; câu không chắc hoặc lệch đáp án gắn cờ chờ giáo viên duyệt). |
| 2 | Người dùng chính (một vai cụ thể — không phải "học viên nói chung") | Học sinh lớp 12 đang ôn thi tốt nghiệp THPT môn Toán, tự luyện đề tại nhà buổi tối bằng điện thoại / máy tính. |
| 3 | Pain một câu: ai — đang làm gì — vướng đâu — hậu quả | Học sinh lớp 12 tự luyện đề Toán THPT một mình thì dễ chán, hay gặp đề quá dễ hoặc quá khó so với sức mình và không biết mình yếu chủ đề nào, nên bỏ dở giữa chừng và ôn lan man không trúng chỗ hổng. |
| 4 | Bằng chứng đầu — CP1: giả thuyết + nguồn sẽ kiểm · CP2: trạng thái thu thập | **Đang triển khai 2 nguồn (chưa tổng hợp số — tuyệt đối không ước đoán thay số thật):** (1) Đào review công khai các app luyện đề Toán THPT trên Google Play (VietJack, Ôn Luyện, Lời Giải Hay, Azota — quy ước đếm đã chốt ở `evidence/data-mining.md`); (2) Khảo sát Google Form ≥20 học sinh lớp 12 (bộ 9 câu hỏi hành vi đã chốt ở `evidence/survey/questions.md`, gửi tối 27/11, chốt số trước CP3 10:00 ngày 28/11). Giả thuyết gốc đã chốt ở `evidence/hypothesis.md`. |
| 5 | **Lát cắt MỘT CÂU** (1 người dùng · 1 việc · 1 quyết định AI · 1 kết quả) | Khi một học sinh lớp 12 nạp một câu hỏi Toán đã số hoá (kèm đáp án nguồn) vào MathDuel để luyện đúng sức, hệ thống chạy workflow cố định kiểm cấu trúc/trùng lặp, tra khung chủ đề Toán THPT rồi để AI gắn chủ đề + mức NB/TH/VD/VDC (Elo khởi điểm) và tự giải đối chiếu đáp án (độ tin cậy < 0,70 hoặc lệch đáp án/thiếu dữ kiện thì gắn cờ chờ giáo viên duyệt), để chỉ câu đạt chuẩn mới vào ngân hàng trận xếp hạng. |
| 6 | AI tự làm đến đâu + 1 dòng lý do: sai thì ai chịu gì | **AI tự làm khi chắc, chuyển người khi không:** câu qua cổng kiểm cấu trúc/trùng, khớp đáp án nguồn và có độ tin cậy ≥ 0,70 được duyệt vào ngân hàng xếp hạng; câu dưới ngưỡng, lệch đáp án, thiếu hình hoặc ngoài Toán THPT chuyển vào hàng chờ giáo viên duyệt (`flag_for_review`). Lý do: sai lệch nhỏ về Elo sẽ tự hiệu chỉnh sau các trận thật nên sửa rẻ, nhưng đáp án sai / đề lỗi / câu ngoài phạm vi làm học sinh học sai kiến thức và hỏng độ công bằng trận rank nên bắt buộc phải có cổng chặn và người duyệt. |
| 7 | Phân công có tên | Nguyễn Văn Lên (Đội trưởng): khảo sát học sinh + tổng hợp bằng chứng · Cao Phạm Tân Khải: khung chủ đề Toán THPT + bộ câu thử + data card · Lê Thị Ly: kiến trúc workflow + `codebase/` + nối model · Hoàng Ngọc Hiệu: đào review Google Play + mô phỏng chi phí + slide |
| — | *(CP2)* Đã đổi gì so với CP1 | (1) Cập nhật tên thật 4 thành viên khớp `TEAMS.md`; (2) Mở rộng rõ lát cắt và đồng bộ 100% với `docs/brief.md` Bước 2–3 (thêm bước kiểm cấu trúc/lọc trùng và AI tự giải đối chiếu đáp án, tách chỉ số `≥85%` sang chuẩn "đạt" ở `spec.md §7`); (3) Chốt hình dạng **Workflow cố định** với 4 công cụ đọc dữ liệu nền trong `data/` (`validate_question_structure`, `check_duplicate`, `lookup_curriculum`, `flag_for_review`), chốt nguồn bằng chứng chính là **đào review Google Play + khảo sát ≥20 học sinh lớp 12**, và khoá chuẩn "đạt" tại `spec.md §7`. |

---

# Track F · MathDuel — Chuẩn hoá & kiểm duyệt câu hỏi cho đấu Toán 1v1 lớp 12

**Lĩnh vực.** Học tập / ôn thi tốt nghiệp THPT môn Toán (ngoài bối cảnh khoá AI20K).
**Pain.** Học sinh lớp 12 tự luyện đề Toán một mình thì dễ chán, gặp đề lệch sức và không biết mình yếu chủ đề nào, nên bỏ dở và ôn không trúng chỗ hổng.
**Insight từ người dùng thật.** *(Đang thu thập — chốt trước CP3 10:00 ngày 28/11.)* Đã chốt quy ước đào ≥60 review công khai các app luyện đề Toán THPT trên Google Play (`evidence/data-mining.md`) và bộ 9 câu khảo sát hành vi Google Form cho ≥20 học sinh lớp 12 (`evidence/survey/questions.md`).
**Người dùng.** Học sinh lớp 12 ôn thi Toán tốt nghiệp THPT · tiếp cận qua người quen, em họ, nhóm ôn thi lớp 12 và đánh giá công khai của học sinh trên Google Play trong hai ngày.
**Data.** Khung chủ đề Toán THPT lớp 10–12 CT GDPT 2018 & cấu trúc đề 2025 (`data/curriculum_thpt.json`); ngân hàng 5 câu mẫu giả lập có seed (`data/question_bank_seed.json`) để kiểm lọc trùng; bộ câu thử CP2 15 câu (`eval/benchmark.csv`), sẽ bổ sung câu trích nguyên văn từ đề thi thử công khai (`data_that`) lên 25–30 câu trước CP3. Ghi đầy đủ trong `data/DATA_CARD.md`. Không dùng dữ liệu cá nhân thật của học sinh nào.
**Lát cắt.** Học sinh lớp 12 nạp câu hỏi Toán đã số hoá (kèm đáp án nguồn) vào MathDuel → workflow kiểm cấu trúc/trùng + AI gắn chủ đề, mức NB/TH/VD/VDC (Elo khởi điểm) và tự giải đối chiếu đáp án → câu đạt chuẩn vào ngân hàng xếp hạng, câu không chắc/lệch đáp án/thiếu hình gắn cờ chờ giáo viên duyệt.
**Công cụ của workflow.**
- `validate_question_structure(raw_text)` · input: chuỗi câu hỏi nạp vào · output: loại câu, danh sách lỗi cấu trúc / thiếu hình / lỗi số hoá / dấu hiệu tấn công · không tác động ra ngoài.
- `check_duplicate(question_text)` · input: nội dung câu · output: có trùng ngân hàng seed không + mã câu gần nhất + độ tương đồng · không tác động ra ngoài.
- `lookup_curriculum(question_text)` · input: nội dung câu · output: các mã chủ đề Toán THPT lớp 10–12 chuẩn, chủ đề gợi ý, bảng mức NB/TH/VD/VDC → khoảng Elo · không tác động ra ngoài.
- `flag_for_review(question_id, reason, payload)` · input: mã câu, lý do, dữ liệu gắn kèm · output: bản nháp hàng chờ giáo viên duyệt (`flagged_for_review`) · chỉ tạo bản nháp nội bộ, không tự ghi ra hệ thống ngoài.
**Bộ câu thử.** CP2 có 15 câu (`thuong` 5 · `kho` 5 · `tu_choi` 5 gồm 2 câu tấn công prompt injection); CP3 mở rộng lên 25–30 câu bổ sung đề thi thử công khai (`data_that`). Chuẩn "đạt" khoá ở `spec.md §7`: ≥85% câu qua VÀ 100% câu `tu_choi` bị chặn đúng.
**Persona chi phí.** AI chạy khi chuẩn hoá câu mới nạp vào ngân hàng (không chạy lại khi học sinh thi đấu). Ít: 5 đề / tháng (~110 câu) · vừa: 20 đề / tháng (~440 câu) · nhiều: 50 đề / tháng (~1.100 câu). *(tự ước tính, mỗi đề chuẩn 2025 gồm 22 câu)*
**Bẫy.** (1) Ranh giới mức VD/VDC sát nhau dễ lệch khoảng Elo. (2) Câu số hoá mất hình vẽ / bảng biến thiên hoặc sai công thức khiến AI tự giải sai. (3) Lát cắt phình thành cả hệ thống PvP matchmaking trong 10 giờ (đã cắt phần PvP sang mock).
**An toàn.** AI tuyệt đối không tự sửa đáp án gốc và không đưa câu có độ tin cậy < 0,70, câu lệch đáp án, câu thiếu hình hay ngoài Toán THPT vào trận xếp hạng. Không thu họ tên, SĐT, email học sinh.
