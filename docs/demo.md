# Demo MathDuel — web kéo thả đề

## Chạy

```
python codebase/web.py
```

Mở http://localhost:8000. Cần `.env` có `MODEL_PROVIDER=openrouter`, `MODEL_NAME=anthropic/claude-haiku-5.5`, `API_KEY=...` (không commit `.env`). Chỉ dùng thư viện chuẩn của Python.

## Luồng

1. Kéo thả file đề `.pdf` hoặc `.docx` (có thể có hình, có bảng đáp án ở cuối đề).
2. **Tách đề** (`codebase/exam_import.py`, 1 lần gọi model): model đọc nguyên file (PDF đọc cả hình; DOCX đọc chữ + ảnh nhúng), chép từng câu, lấy đáp án từ bảng đáp án, mô tả khách quan hình nếu có. Model **không giải, không sửa đáp án** ở bước này.
3. Mỗi câu được ghép thành một dòng `đề … | Đáp án nguồn: …` và đi qua đúng luồng 5 bước của `agent.py` (kiểm cấu trúc → trùng → tra khung chủ đề → model gắn nhãn + tự giải → cổng chặn).
4. Mỗi câu hiện một thẻ: trạng thái (vào xếp hạng / chờ giáo viên duyệt / trùng), chủ đề, mức + Elo khởi điểm, đáp án nguồn, đáp án AI tự giải, độ tin cậy, lý do.

Câu có hình: bước tách đề thêm `[Mô tả hình (AI đọc từ đề): …]` vào đề, nên câu không bị chặn là "thiếu hình". Mô tả hình có thể sai, vì vậy tự giải + đối chiếu đáp án vẫn là chốt chặn, và model thường tự gắn cờ để giáo viên đối chiếu hình gốc.

## Đề mẫu

`data/demo/de-mau.pdf` và `data/demo/de-mau.docx` (nhóm tự soạn, `synthetic`; sinh lại: `python data/demo/make_demo_exam.py`, cần Pillow). Đề có 7 câu: 1 câu có đồ thị, 1 câu lớp 11 (cấp số nhân), 1 câu ghi sai đáp án cố ý (Phần I câu 5: đúng là A = 4, đề ghi C), 1 câu đúng/sai, 1 câu trả lời ngắn. Trên trang web có nút bấm thử ngay hai đề này.

Kết quả thử 27/11 (Haiku 5.5): cả hai file đều tách đủ 7/7 câu · 5 câu vào xếp hạng · 2 câu chờ duyệt (câu 5 lệch đáp án nguồn; câu 1 có hình, model tự gắn cờ để giáo viên đối chiếu hình gốc).

## Kịch bản video 30 giây

1. (0–5s) Mở trang, kéo thả `de-mau.pdf` vào ô.
2. (5–20s) Chờ tách đề → thẻ từng câu hiện dần: chỉ vào câu cấp số nhân lớp 11 được vào xếp hạng kèm chủ đề, mức, Elo.
3. (20–30s) Chỉ vào câu 5: "đáp án nguồn C, AI tự giải ra 4 (A), lệch → chờ giáo viên duyệt, không tự sửa đáp án". Chỉ vào ô tổng: 5 vào xếp hạng · 2 chờ duyệt.

## Giới hạn

- Đề scan mờ, công thức phức tạp, hình nhiều chi tiết có thể bị chép sai; DOCX có ảnh dạng EMF/WMF (vẽ bằng công cụ của Word) không đọc được.
- Một đề ~22 câu: tách đề ~10–30 giây, kiểm duyệt song song 4 câu một lúc.
- Web không lưu đề và không ghi vào ngân hàng câu; chỉ hiển thị đề xuất.

## Giữ hình của từng câu (cập nhật 27/11 22:00)

- Đề Word: lưu đúng ảnh [HÌNH k] của câu.
- Đề PDF: `pdf_figure_crops` (PyMuPDF, không gọi model) tìm "PHẦN …" và "Câu n" để xác định vùng của từng câu, lấy khung bao các nét vẽ/ảnh trong vùng (cộng các nhãn chữ quanh hình), rồi cắt ở độ phân giải 2x. Dừng khi gặp "PHẦN I" lần hai (phần lời giải). Không thấy nét vẽ thì cắt cả vùng câu.
- Hình hiện ngay trên thẻ câu. Nút **Tải ngân hàng câu (ngan-hang-cau.json)** xuất mọi câu kèm phương án, đáp án, hình PNG (base64), chủ đề, mức, Elo và trạng thái duyệt, để phần đề PvP dùng lại.
- Cài: `python -m pip install pymupdf`. Thử với đề rèn kỹ năng Toán 12 THPT Ngô Sĩ Liên: cắt đúng 7/7 hình (đồ thị, hình không gian, sơ đồ ngôi nhà Oxyz có đủ nhãn toạ độ).
- Giới hạn: đề 2 cột hoặc hình đặt lệch sang câu khác có thể bị cắt sai; giáo viên cần xem hình khi duyệt.

## Web đầy đủ (cập nhật 28/11 00:30)

Chạy `python codebase/web.py` → http://localhost:8000. Đăng nhập bằng tên đăng nhập + mật khẩu (băm PBKDF2-SHA256, phiên token 7 ngày, mỗi tab trình duyệt một phiên). Học sinh tự đăng ký được; tài khoản demo (2 giáo viên, 7 học sinh ở nhiều mức Elo): `docs/demo-accounts.md`, tạo lại bằng `python codebase/seed_demo.py --reset`. Dữ liệu lưu ở `data/mathduel.db` và `data/bank_figs/` (không commit; xoá 2 thứ này để làm lại từ đầu).

**Giáo viên**
- *Nạp đề:* kéo thả PDF/DOCX như trên. Câu `approved_for_rank` vào ngân hàng xếp hạng ngay; câu bị gắn cờ vào *Duyệt câu*; câu trùng nội dung với câu đã có thì bỏ qua.
- *Duyệt câu:* chỉ câu AI không chắc, độ tin cậy thấp nhất lên trước; xem hình, lý do, đáp án AI tự giải; sửa chủ đề / mức / đáp án rồi *Duyệt vào xếp hạng* hoặc *Loại*.
- *Ngân hàng câu:* số câu theo chủ đề, Elo AI gắn → Elo hiện tại (tự hiệu chỉnh theo kết quả làm bài), lượt làm, % đúng.

**Học sinh**
- *Test xếp hạng:* 10 câu thích ứng (đúng → câu sau khó hơn), bắt đầu Elo 1000, K giảm 160 → 40 → Elo ban đầu + Elo theo chủ đề. Chưa làm test thì không vào PvP.
- *PvP:* "Tìm đối thủ xếp hạng" chỉ ghép người lệch tối đa ±100 Elo; sau 30 giây không có ai thì tự ghép với máy cùng Elo. Theo quyết định của nhóm, máy hiện như một người chơi bình thường (tên + Elo), không báo là máy; đổi `BOT_DISCLOSE = True` trong `codebase/game.py` để hiện rõ "Máy (bot)".
- *Xem lời giải:* sau mỗi câu test xếp hạng, và ở bảng xem lại sau trận PvP / bài tự luyện, học sinh bấm "Xem lời giải" ở câu muốn xem. Ưu tiên lời giải có trong đề (bước tách đề chép lại nếu đề có phần lời giải); không có thì AI viết lời giải bám đáp án đã duyệt, gọi model 1 lần / câu rồi lưu lại (`codebase/solution.py`). Chỉ mở sau khi đã làm câu đó / trận đã kết thúc.
- *Tự luyện tập:* 10 câu quanh Elo của học sinh, hoặc theo chủ đề / chủ đề yếu nhất (chủ đề ít câu thì bù câu gần Elo), 15 phút, chấm điểm như đề 2025 quy ra thang 10, xem lại đáp án từng câu và chủ đề nên luyện thêm. Không đổi Elo người chơi; Elo câu cập nhật nhẹ (K 8). 6 câu (3 trắc nghiệm · 2 đúng/sai · 1 trả lời ngắn) chọn quanh Elo trung bình hai người, 8 phút. Điểm như đề 2025 (0,25 · 0,1/0,25/0,5/1 · 0,5); bằng điểm thì ai nộp nhanh hơn thắng. Sau trận: Elo người (K 64 trong 15 trận đầu, sau đó 20), Elo theo chủ đề, Elo câu (K 16); câu trả lời < 3 giây bị đánh dấu.
- *Bảng xếp hạng.*

**Kịch bản demo 2 phút:** (1) Giáo viên nạp `de-mau.pdf` → 6 câu vào xếp hạng, câu 5 sai đáp án vào *Duyệt câu* → sửa đáp án thành A → Duyệt. (2) Mở tab ẩn danh, đăng nhập học sinh, làm test xếp hạng → có Elo + Elo theo chủ đề. (3) "Tìm đối thủ xếp hạng" một mình → sau 30 giây ghép với máy → câu có hình hiện đúng hình → kết quả, Elo thay đổi. (3b) "Tự luyện tập" 10 câu / 15 phút → điểm thang 10 + chủ đề nên luyện. (4) Tab thứ ba, học sinh khác → "Tìm đối thủ" ở cả hai tab → trận người–người.

Giới hạn: bản chạy trên máy, chưa có HTTPS hay khôi phục mật khẩu; trận lưu trong bộ nhớ (tắt server là mất trận đang chơi, Elo đã lưu vẫn còn); ngân hàng nhỏ thì câu trong trận có thể lặp lại.
