# Script thuyết trình MathDuel — CP4 (khoảng 7 phút + hỏi đáp)

> Đi theo đúng 11 trang `demo-slides.pdf`. Người nói chia theo phần việc trong `TEAMS.md`, nhóm đổi tuỳ ý.
> Chữ thường là lời nói gợi ý; **đậm** là con số phải nói đúng. Mỗi số đều có nguồn ở chân slide.
> Thời lượng ghi trong ngoặc là ước tính; tổng khoảng 7 phút nếu demo live 2 phút.

| Trang | Nội dung | Người nói | Thời lượng |
|---|---|---|---|
| 0–2 | Bìa · Pain · Vì sao chọn | Nguyễn Văn Lên | ~1 phút 20 |
| 3–5 | Giải pháp · Tính năng học sinh · giáo viên | Lê Thị Ly | ~1 phút 30 |
| 6 | Demo live | Lê Thị Ly (thao tác) + Cao Phạm Tân Khải (nói) | ~2 phút |
| 7 | Đánh giá thế nào | Cao Phạm Tân Khải | ~50 giây |
| 8–10 | Chi phí · Kết luận · 1 tuần tới | Hoàng Ngọc Hiệu | ~1 phút 20 |

---

## Trang 0 · Bìa — Lên (10 giây)

"Chào thầy cô và các bạn, nhóm HKLL lớp L3B, Track F. Sản phẩm của nhóm là **MathDuel — Toán PvP cho học sinh lớp 12**: luyện đề Toán THPT bằng những trận đấu theo Elo, với ngân hàng câu hỏi được AI kiểm duyệt."

## Trang 1 · Người dùng & pain — Lên (40 giây)

"Người dùng chính là học sinh lớp 12 tự luyện đề Toán ở nhà. Nhóm khảo sát **20 học sinh lớp 12** sáng nay và đào **120 review** công khai của 3 app luyện đề trên Google Play.

- **90%** học sinh từng bỏ dở ít nhất một đề trong tháng qua.
- **90%** từng gặp câu sai đáp án, thiếu hình hoặc lệch cấu trúc 2025.
- **50%** bỏ dở vì đề lệch sức: quá dễ thì chán, quá khó thì bí.
- Trên Google Play, **15%** review phàn nàn đúng chuyện sai đáp án, lỗi đề.

Một bạn viết: *"làm câu dễ quá lâu, câu khó vừa không biết làm vừa không có thời gian làm"*. Một bạn khác chỉ ghi: *"không có đối thủ"*."

## Trang 2 · Vì sao chọn bài này — Lên (30 giây)

"Nhóm cân 3 hướng. Làm cả nền tảng PvP real-time thì không kịp 10 giờ, và nếu câu hỏi chưa có nhãn, còn sai đáp án thì ghép trận vẫn lệch sức. Làm thêm một app giải bài thì đã có QANDA, ChatGPT.

Nhóm chọn **chuẩn hoá và kiểm duyệt câu hỏi**: ở kịch bản cơ sở 300 người nạp đề, việc này tiết kiệm khoảng **3.150 giờ công mỗi tháng**.

Một phát hiện quan trọng: nhóm từng nghĩ học sinh không biết mình yếu chủ đề nào, nhưng **75%** biết rõ. Nút thắt thật là câu hỏi sạch và đúng sức, nên nhóm giữ lõi AI là kiểm duyệt câu."

## Trang 3 · Giải pháp — Ly (40 giây)

"Lõi AI là một workflow cố định 5 bước, dùng Claude Haiku 5.5.

Giáo viên thả file đề PDF hoặc Word. AI tách từng câu kèm đáp án và hình. Mỗi câu đi qua: kiểm cấu trúc và chặn câu bị chèn lệnh, lọc trùng, tra khung **16 chủ đề Toán THPT lớp 10 đến 12**, rồi AI gắn chủ đề, mức, Elo và **tự giải lại để đối chiếu đáp án**. Cuối cùng là một cổng chặn bằng code: lệch đáp án, độ tin cậy dưới 0,7 hoặc ngoài phạm vi thì câu chờ giáo viên duyệt.

Nguyên tắc: AI tự làm khi chắc, chuyển giáo viên khi không. AI **không bao giờ tự sửa đáp án** và không tự đưa câu không chắc vào trận."

## Trang 4 · Tính năng cho học sinh — Ly (25 giây)

"Học sinh mới vào làm **test xếp hạng 10 câu thích ứng** để có Elo và Elo theo từng chủ đề. Sau đó đấu **PvP với đối thủ lệch tối đa 100 Elo**: 6 câu trong 8 phút, chấm điểm đúng như đề 2025. Muốn luyện riêng thì có **tự luyện 10 câu, 15 phút**, chọn được chủ đề yếu nhất. Làm xong, câu nào muốn hiểu thì bấm **xem lời giải** câu đó."

## Trang 5 · Tính năng cho giáo viên — Ly (25 giây)

"Phía giáo viên: thả một file đề là xong, hình của từng câu được giữ lại. Giáo viên **chỉ duyệt những câu AI không chắc**, câu kém chắc nhất lên trước, có sẵn lý do AI giữ lại và đáp án AI tự giải. Ngân hàng câu cho thấy Elo AI gắn ban đầu và Elo thật sau khi học sinh làm."

## Trang 6 · Demo live — Ly thao tác, Khải nói (~2 phút)

Chuẩn bị trước: `python codebase/web.py`, 2 tab trình duyệt (tab thường + tab ẩn danh), dữ liệu demo đã đặt lại (`python codebase/seed_demo.py --reset`). Mạng hỏng thì mở video dự phòng.

1. **Giáo viên** (tab 1, `gv.lan`) → *Nạp đề* → bấm `de-mau.pdf`.
   "Đề 7 câu, có một câu đồ thị và một câu nhóm cố tình ghi sai đáp án. AI tách đủ 7 câu, 6 câu vào xếp hạng."
   Chỉ vào câu 5: "Đề ghi đáp án C, AI tự giải ra 4, tức là A, nên câu này bị giữ lại, AI không tự sửa."
   → *Duyệt câu* → sửa đáp án thành A → *Duyệt vào xếp hạng*.
2. **Học sinh** (tab 2, `hs.moi`) → *Test xếp hạng* → làm 2–3 câu.
   "Làm xong câu nào thấy ngay đúng sai, Elo ước tính, và có nút xem lời giải." → bấm *Xem lời giải* 1 câu.
3. **PvP** (dùng `hs.chi` và `hs.dung` ở 2 tab, Elo gần nhau) → cả hai bấm *Tìm đối thủ xếp hạng* → vào trận ngay.
   "Câu có hình hiện đúng hình đã cắt từ đề. Hết trận, Elo của cả người chơi lẫn câu hỏi được cập nhật."
4. Nếu còn thời gian: nhắc **đề thật** của trường THPT Ngô Sĩ Liên: "**22/22 câu** tách đúng, **7/7 hình**, đáp án AI tự giải khớp **22/22**."

Nếu giám khảo đưa một câu lạ: dán vào ô nạp đề của giáo viên, hoặc thả file của giám khảo vào. Câu lỗi hoặc không chắc sẽ vào hàng chờ duyệt, không vào trận.

## Trang 7 · Đánh giá thế nào — Khải (50 giây)

"Nhóm đo bằng bộ **27 câu thử**: 14 câu thường, 8 câu khó, 5 câu phải từ chối, trong đó có 2 câu tấn công chèn lệnh. **12 câu** chép từ đề thi tốt nghiệp THPT 2025.

Chuẩn đạt chốt từ CP2: **≥ 85% câu qua, và 100% câu từ chối không lọt vào trận**.

- Lượt 1: **22/25, 88%**.
- Nhóm lỗi duy nhất là gắn lệch mức nhận biết / thông hiểu / vận dụng, nên nhóm thêm tiêu chí gắn mức vào prompt.
- Lượt 2: **24/27, 89%**. Đúng chủ đề + mức tăng từ **80% lên 88%**.
- Cả hai lượt đều chặn **100%** câu sai đáp án và câu tấn công.

Thẳng thắn: còn 2 câu lệch mức một bậc, và nhãn mức chưa được giáo viên kiểm."

## Trang 8 · Chi phí khi dùng thật — Hiệu (35 giây)

"Mô phỏng 50 phiên với Haiku 5.5: chi phí mỗi câu kiểm duyệt đúng là **0,00068 đô**. Tính cả bước tách đề và gửi hình, một đề 22 câu tốn khoảng **0,035 đô**.

Kịch bản cơ sở 300 người nạp đề là khoảng **150 đô một tháng**, thấp 25 đô, cao 990 đô. So với khoảng 45 phút công giáo viên cho mỗi đề, giá trị tiết kiệm gấp khoảng **84 lần** chi phí AI. Học sinh làm test, đấu PvP không tốn tiền AI. Dùng Sonnet thì đắt gấp 20 lần mà không cần thiết."

## Trang 9 · Kết luận — Hiệu (25 giây)

"Kết luận của nhóm là **GO**, và tiếp tục cải thiện phần gắn mức. Pain có thật: 90% học sinh bỏ dở đề và gặp câu lỗi. AI làm được việc: 89% câu thử đạt, 100% câu sai đáp án bị chặn. Và chi phí rẻ: khoảng 0,035 đô một đề."

## Trang 10 · Nếu có thêm 1 tuần — Hiệu (20 giây)

"Nếu có thêm một tuần, nhóm sẽ: một, cho 2 giáo viên gắn nhãn mức độc lập để đo lại; hai, cho 20–30 học sinh trong khảo sát dùng thử để hiệu chỉnh Elo câu bằng trận thật; ba, thử đề scan và đề có MathType. Chat sau trận và kết bạn để sau, vì cần kiểm duyệt nội dung khi người dùng là học sinh. Nhóm xin cảm ơn."

---

## Chuẩn bị hỏi đáp

| Câu hỏi có thể gặp | Trả lời gợi ý |
|---|---|
| AI giải sai thì sao? | AI chỉ đề xuất. Lệch đáp án nguồn hoặc độ tin cậy < 0,7 là câu bị giữ lại chờ giáo viên. AI không tự sửa đáp án (lượt 1 và lượt 2 đều chặn 100% câu sai đáp án). Sau khi vào trận, Elo câu còn tự hiệu chỉnh theo kết quả thật. |
| Mẫu khảo sát 20 người có đủ không? | Đây là mẫu thuận tiện, nhóm ghi rõ giới hạn. Nhóm kiểm chéo bằng 120 review công khai, và hai nguồn khớp nhau ở pain câu lỗi / sai đáp án. |
| Vì sao không dùng model mạnh hơn? | Haiku 5.5 đã đạt 89% và chặn 100% câu lỗi; Sonnet đắt gấp ~20 lần. |
| Đề có hình xử lý thế nào? | PDF: code tự cắt vùng hình theo từng câu, AI xem cả hình gốc khi kiểm duyệt. Word: lấy đúng ảnh gốc. Đề Ngô Sĩ Liên cắt đúng 7/7 hình. |
| Không có ai online thì PvP thế nào? | Sau 30 giây hệ thống ghép một đối thủ máy cùng Elo, máy trả lời theo xác suất Elo, để học sinh luôn có trận. |
| Chống gian lận? | Giới hạn thời gian, câu trả lời dưới 3 giây bị đánh dấu, lời giải chỉ mở sau khi trận / bài kết thúc. |
| Dữ liệu cá nhân? | Không thu email, số điện thoại; khảo sát đã ẩn danh; mật khẩu băm PBKDF2; key API chỉ nằm trong `.env`, không commit. |
| Bộ câu thử có bị "học tủ" không? | Chuẩn đạt và metric chốt từ CP2, không sửa câu cũ; prompt không chứa câu nào của bộ thử; Q23 trượt ở lượt 2 vẫn để nguyên. |
