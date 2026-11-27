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
