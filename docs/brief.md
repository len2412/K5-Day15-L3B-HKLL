# Brief: MathDuel (tên tạm)

**Vấn đề:** Học sinh lớp 12 tự luyện đề Toán dễ chán, hay gặp đề không vừa sức, và không biết mình yếu chủ đề nào.

**Giải pháp:** Web đấu 1v1 luyện đề Toán THPT theo kiểu chess.com.

## Luồng chính

1. Tải đề: giáo viên hoặc bất kỳ ai tải đề PDF/ảnh có đáp án lên.
2. AI chuẩn hóa: tách từng câu theo 3 phần (trắc nghiệm, đúng/sai, trả lời ngắn), gắn chủ đề và gán elo khởi điểm cho câu (lấy mốc NB/TH/VD/VDC).
3. Kiểm duyệt 3 lớp: (1) máy kiểm tra cấu trúc và lọc câu trùng bằng embedding; (2) AI tự giải lại để so đáp án và chấm độ tin cậy (<0,7 thì đánh dấu); (3) người duyệt những câu bị đánh dấu, cộng nút "Báo lỗi câu này" trong trận. Câu chưa duyệt không vào trận rank, chỉ ở chế độ luyện tự do.
4. Xếp hạng đầu vào: tài khoản mới làm khoảng 10 câu thích ứng để có elo ban đầu; elo tạm thời 10–20 trận đầu (±50–80), sau đó ±15–20.
5. Thi đấu: ghép đối thủ cùng elo, chọn 8–10 câu hợp elo cả hai từ đủ 3 phần, cùng làm một bộ câu có giới hạn thời gian. Nhiều điểm hơn thì thắng, bằng điểm thì ai nhanh hơn thắng; phần đúng/sai tính điểm theo từng ý.
6. Sau trận: người chơi và cả câu hỏi đều được cập nhật elo. Học sinh xem lời giải chi tiết (đã đối chiếu đáp án) và elo theo chủ đề. Chế độ Rank và Luyện tự do tách riêng. Chống gian lận: giới hạn thời gian, phát hiện trả lời nhanh bất thường.

## Lõi AI cho hackathon

CP2 nhận một câu đã số hoá kèm đáp án, chạy model giả và trả thẻ sẵn sàng hoặc lý do cần giáo viên duyệt. CP3 nối model thật cho lát cắt này. OCR, lọc trùng và PvP đầy đủ thuộc lộ trình sản phẩm.

## Chỉ số đo

- % tag chủ đề khớp giáo viên (≥85% trên 20–30 câu)
- % câu AI tự giải khớp đáp án
- CP2 đối chiếu mức và Elo quy đổi với nhãn tham chiếu. Sai lệch với Elo thực nghiệm cần dữ liệu trận thật.

## Việc cần làm ngay

- Điền tên nhóm vào canvas/TEAMS.md
- Cho lab coach xem thẻ đề trước 17:00
- Hẹn phỏng vấn học sinh lớp 12 (≥3 phỏng vấn hoặc ≥20 khảo sát, ≥5 trích dẫn trước CP3)
