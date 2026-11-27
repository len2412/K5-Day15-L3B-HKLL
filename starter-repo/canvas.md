# Canvas — HKLL · Track F

> Điền ở guide bước 1.4. CP1 17:00 Thứ Sáu 27/11: nộp bản đầu, đủ 7 dòng (dòng 4 được ghi giả thuyết + nguồn sẽ kiểm).
> CP2 19:30 Thứ Sáu 27/11: cập nhật (số bằng chứng đầu, lát cắt đã chốt) và điền dòng "Đã đổi gì so với CP1".
> Track F: chép thêm thẻ đề của nhóm (khung trong file track F) xuống dưới bảng này.

| # | Dòng | Nhóm điền |
|---|---|---|
| 1 | Track + lát cắt dự kiến | Track F (Làn khác) · Web app đấu 1v1 luyện đề Toán THPT theo elo; lát cắt dự kiến: gắn chủ đề + elo khởi điểm cho câu hỏi đã số hoá, câu không chắc thì chờ giáo viên duyệt. |
| 2 | Người dùng chính (một vai cụ thể — không phải "học viên nói chung") | Học sinh lớp 12 đang ôn thi tốt nghiệp THPT môn Toán, tự luyện đề tại nhà buổi tối bằng điện thoại / máy tính. |
| 3 | Pain một câu: ai — đang làm gì — vướng đâu — hậu quả | Học sinh lớp 12 tự luyện đề Toán THPT một mình thì dễ chán, hay gặp đề quá dễ hoặc quá khó so với sức mình và không biết mình yếu chủ đề nào, nên bỏ dở giữa chừng và ôn lan man không trúng chỗ hổng. |
| 4 | Bằng chứng đầu — CP1: giả thuyết + nguồn sẽ kiểm · CP2: số đầu tiên + 1 trích dẫn | CP1 — Giả thuyết: phần lớn học sinh lớp 12 tự luyện đề bỏ dở ≥1 đề / tuần và không nói được 2 chủ đề mình yếu nhất. Nguồn sẽ kiểm: phỏng vấn ≥3 học sinh lớp 12 về lần luyện đề gần nhất; khảo sát Google Form ≥20 học sinh; đào review công khai của các app luyện đề trên Google Play. CP2 — Đang thu thập: 0/3 phỏng vấn đã hoàn tất tại thời điểm nộp; 0 khảo sát đã ghi nhận; chưa có số đầu hay trích dẫn hoàn chỉnh. Lịch hẹn và trạng thái cập nhật trong `evidence/summary.md`. |
| 5 | **Lát cắt MỘT CÂU** (1 người dùng · 1 việc · 1 quyết định AI · 1 kết quả) | Khi một học sinh lớp 12 vào trận xếp hạng để luyện đúng chủ đề và đúng sức, AI đọc từng câu hỏi đã số hoá rồi gắn chủ đề và elo khởi điểm theo 4 mức NB/TH/VD/VDC (câu không chắc thì gắn cờ chờ giáo viên duyệt, không đưa vào trận xếp hạng), để ≥85% câu được gắn đúng chủ đề so với giáo viên trên bộ thử 20–30 câu. |
| 6 | AI tự làm đến đâu + 1 dòng lý do: sai thì ai chịu gì | AI tự làm khi chắc, chuyển người khi không: câu độ tin cậy cao vào thẳng ngân hàng câu, câu độ tin cậy thấp chờ giáo viên duyệt. Lý do: gắn sai chủ đề / độ khó thì học sinh bị ghép câu lệch sức và nhận phân tích sai chỗ yếu, nhưng elo câu tự hiệu chỉnh sau các trận thật nên lỗi nhỏ sửa được rẻ; lỗi nặng (đáp án sai, đề lỗi) phải có người chặn trước. |
| 7 | Phân công có tên | Nguyễn Văn Lên: phỏng vấn + khảo sát + tổng hợp bằng chứng · Cao Phạm Tân Khải: khung dữ liệu Toán 12 + bộ câu thử · Lê Thị Ly: workflow + codebase + nối model · Hoàng Ngọc Hiệu: mô phỏng chi phí + slide |
| — | *(CP2)* Đã đổi gì so với CP1 | Khóa lát cắt từ web app đấu 1v1 sang cổng chuẩn hoá, gắn chủ đề/Elo và kiểm duyệt câu hỏi, vì đây là lõi đo được và làm trọn trong 10 giờ; bổ sung quy tắc gắn cờ câu thiếu dữ kiện, ngoài phạm vi và câu prompt injection; ghi minh bạch trạng thái bằng chứng đang thu thay vì kết luận pain chưa có số liệu. |

---

# Track F · Đấu Toán 1v1 cho học sinh lớp 12 (tên tạm)

**Lĩnh vực.** Học tập / ôn thi tốt nghiệp THPT môn Toán (ngoài bối cảnh khoá AI20K).
**Pain.** Học sinh lớp 12 tự luyện đề Toán một mình thì dễ chán, gặp đề lệch sức và không biết mình yếu chủ đề nào, nên bỏ dở và ôn không trúng chỗ hổng.
**Insight từ người dùng thật.** *(Chưa có, đang thu.)* Sẽ hỏi ≥3 học sinh lớp 12 về lần luyện đề gần nhất (làm đề nào, bỏ ở đâu, vì sao) và gửi khảo sát ≥20 học sinh.
**Người dùng.** Học sinh lớp 12 ôn thi Toán · gặp qua người quen / em họ / nhóm Facebook ôn thi / trường cũ của thành viên trong hai ngày.
**Data.** Đề thi thử các trường đã công bố công khai, có đáp án (ghi nguồn từng đề trong `data/DATA_CARD.md`); kết quả trận dùng để chạy thử là dữ liệu giả có seed. Không dùng dữ liệu thật của học sinh nào.
**Lát cắt.** Một học sinh lớp 12 vào trận xếp hạng để luyện đúng sức, AI gắn chủ đề + elo khởi điểm cho từng câu hỏi (không chắc thì chờ giáo viên duyệt), để ≥85% câu gắn đúng chủ đề so với giáo viên.
**Công cụ của agent.** `tag_question` · input: nội dung câu + loại câu (trắc nghiệm / đúng-sai / trả lời ngắn) · output: chủ đề, mức NB/TH/VD/VDC, elo khởi điểm, độ tin cậy · không tác động ra ngoài. `flag_for_review` · input: mã câu + lý do · output: câu vào hàng chờ giáo viên · chỉ ghi vào hàng chờ nội bộ.
**Bộ câu thử.** Mỗi câu thử là một câu đề thật kèm nhãn chủ đề + mức do giáo viên gắn; đạt khi AI gắn đúng chủ đề và elo nằm trong khoảng của mức (NB 800–1100 · TH 1100–1400 · VD 1400–1700 · VDC 1700+). Phải từ chối (gắn cờ): câu thiếu hình / bảng, câu số hoá lỗi, câu không phải Toán lớp 12.
**Persona chi phí.** AI tốn tiền khi gắn nhãn câu mới, không tốn theo trận. Ít: nạp 5 đề / tháng (~110 câu) · vừa: 20 đề / tháng (~440 câu) · nhiều: 50 đề / tháng (~1.100 câu). *(tự ước tính, mỗi đề 22 câu)*
**Bẫy.** (1) Gắn sai mức VD/VDC vì hai mức này sát nhau. (2) Đề số hoá mất công thức / hình nên AI đọc sai đề. (3) Lát cắt phình thành cả nền tảng (matchmaking, xếp hạng, phân tích) không kịp 10 giờ.
**An toàn.** AI không được sửa đáp án hay tự đưa câu không chắc vào trận xếp hạng. Không thu thông tin cá nhân học sinh ngoài tên hiển thị; không xin mật khẩu, OTP.
