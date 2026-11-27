# Data card — dữ liệu bản chạy thử dùng (Nhóm HKLL · Track F · MathDuel)

> Bản đầu cho **CP2 (19:30 Thứ Sáu 27/11)** — sẽ bổ sung nguồn đề thi thử công khai (`data_that`) khi mở rộng bộ câu thử lên 20–30 câu trước **CP3 (10:00 Thứ Bảy 28/11)**.
> Toàn bộ dữ liệu dưới đây là khung chương trình công khai hoặc dữ liệu tự dựng có seed (`synthetic`). **Không sử dụng dữ liệu cá nhân thật của học sinh nào** và **không tính làm bằng chứng pain**.

---

## Dataset 1 · Khung chương trình Toán 12 & thang Elo (`data/curriculum_toan12.json`)

| Thuộc tính | Chi tiết |
|---|---|
| Dùng để làm gì | Nguồn sự thật (ground truth taxonomy) cho công cụ `lookup_curriculum` và cổng kiểm duyệt trong `codebase/agent.py` |
| Từ đâu | Tổng hợp từ Chương trình GDPT 2018 môn Toán lớp 12 và Cấu trúc định dạng đề thi tốt nghiệp THPT từ năm 2025 (Quyết định 764/QĐ-BGDĐT của Bộ GD&ĐT) |
| Xử lý những bước gì | Chuẩn hoá 6 mã chủ đề (`HAM_SO`, `VECTO_OXYZ`, `THONG_KE`, `NGUYEN_HAM_TICH_PHAN`, `XAC_SUAT`, `HINH_KHONG_GIAN_CO_DIEN`), danh sách từ khoá nhận diện, 3 định dạng câu hỏi (`trac_nghiem`, `dung_sai`, `tra_loi_ngan`), và bảng ánh xạ 4 mức nhận thức NB/TH/VD/VDC sang khoảng Elo khởi điểm (`800–1100`, `1100–1400`, `1400–1700`, `1700–2000`) |
| Số dòng / số mục | 6 chủ đề · 4 mức độ · 3 định dạng câu · ngưỡng độ tin cậy `0.70` |
| Phiên bản / ngày lấy | `CT-GDPT-2018-Toan12-v1` · ngày dựng 27/11/2026 |
| Nhãn | thật (chuẩn hoá từ khung chương trình công khai) |
| Giới hạn | Chủ đề `HINH_KHONG_GIAN_CO_DIEN` có thể giao thoa với `VECTO_OXYZ` khi bài toán giải được bằng tọa độ hoá; bảng ánh xạ NB/TH/VD/VDC → Elo là quy ước thiết kế của nhóm (sẽ tự hiệu chỉnh khi có trận thật) |

---

## Dataset 2 · Ngân hàng câu mẫu kiểm lọc trùng (`data/question_bank_seed.json`)

| Thuộc tính | Chi tiết |
|---|---|
| Dùng để làm gì | Nguồn đối chiếu cho công cụ `check_duplicate` nhằm phát hiện câu hỏi trùng lặp trước khi nạp vào ngân hàng trận xếp hạng |
| Từ đâu | Nhóm tự dựng câu hỏi Toán 12 cơ bản theo cấu trúc CT GDPT 2018 để mô phỏng ngân hàng đang có sẵn |
| Xử lý những bước gì | Sinh/soạn thủ công kèm `seed: 20261127`, chuẩn hoá trường `id, format, topic_code, level, elo, text, answer`, thành viên kiểm lại đáp án từng câu (5/5 câu đã kiểm tay) |
| Số dòng / số mục | 5 câu mẫu (`SEED-001` → `SEED-005`) |
| Phiên bản / ngày lấy | v1 · 27/11/2026 |
| Nhãn | `synthetic` (seed `20261127`) |
| Giới hạn | Số lượng nhỏ (5 câu), đủ để kiểm chứng luồng lọc trùng ở bản chạy thử; không đại diện cho kích thước ngân hàng thật hàng nghìn câu |

---

## Dataset 3 · Bộ câu thử đánh giá (`eval/benchmark.csv`)

| Thuộc tính | Chi tiết |
|---|---|
| Dùng để làm gì | Đánh giá chất lượng bản chạy thử qua `python run.py eval` và `python run.py score` |
| Từ đâu | Bản CP2 (15 câu): nhóm tự biên soạn (`tu_viet`) và 1 câu trích từ `question_bank_seed.json` (`sinh_seed`) bám sát cấu trúc đề thi tốt nghiệp THPT 2025 và 4 lớp chỗ khó trong `spec.md` §5. **Kế hoạch CP3:** bổ sung thêm 10–15 câu nguyên văn từ đề thi thử tốt nghiệp THPT môn Toán công khai của các Sở GD&ĐT / trường THPT (`data_that`, ghi rõ tên đề, link và ngày xem) để đạt 25–30 câu và ≥ 1/3 câu từ `data_that` / `nguoi_dung` |
| Xử lý những bước gì | Thiết kế theo lưới input (3 định dạng × 6 chủ đề × 4 mức độ × trạng thái đáp án đúng/sai/thiếu dữ kiện/lỗi cấu trúc/tấn công); 2 thành viên kiểm chéo đáp án và `pass_criterion` |
| Số dòng / số mục | CP2: 15 câu (`thuong` 5 · `kho` 5 · `tu_choi` 5, gồm 2 câu tấn công) |
| Phiên bản / ngày lấy | v1 (CP2) · 27/11/2026 |
| Nhãn | CP2: `tu_viet` + `sinh_seed` (sẽ bổ sung `data_that` trước CP3) |
| Giới hạn | Bản CP2 chưa có đủ ≥ 1/3 câu từ đề thi thử công khai (`data_that`) — sẽ bổ sung trước CP3 (10:00 Thứ Bảy 28/11) theo đúng luật chỉ thêm câu mới, không sửa `expected` của câu đã có |
