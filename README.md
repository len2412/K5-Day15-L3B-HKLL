# HKLL — MathDuel: Chuẩn hoá & kiểm duyệt câu hỏi Toán THPT

**Thành viên, lớp, track:** Nhóm **HKLL** · Lớp **L3B** · Track **F (Làn khác)** — chi tiết xem [TEAMS.md](TEAMS.md).

**Lát cắt MỘT CÂU:** Khi một học sinh lớp 12 hoặc giáo viên nạp câu hỏi Toán đã số hoá (kèm đáp án nguồn) vào MathDuel để luyện đúng sức, hệ thống chạy **workflow cố định 5 bước** (kiểm cấu trúc & chống injection → lọc trùng → tra khung chủ đề Toán THPT → AI gắn chủ đề, mức NB/TH/VD/VDC + Elo khởi điểm và tự giải đối chiếu đáp án → cổng chặn rủi ro cứng bằng code chuyển câu không chắc / lệch đáp án / thiếu hình sang hàng chờ giáo viên duyệt), để chỉ câu đạt chuẩn mới vào ngân hàng trận xếp hạng.

- **Bằng chứng pain (2 nguồn độc lập đạt ngưỡng):** `24/120 (20,0%)` review Google Play nêu pain (`18/120 = 15,0%` sai đáp án / giải sai / lỗi đề) + khảo sát thật `n = 20` học sinh lớp 12 (`18/20 = 90%` từng bỏ dở đề; `18/20 = 90%` từng gặp đề sai đáp án / thiếu hình; `10/20 = 50%` gặp đề lệch sức) — xem [evidence/summary.md](evidence/summary.md).
- **Đánh giá (chuẩn §7 chốt tại CP2: ≥ 85% tổng câu qua & 100% `tu_choi` bị chặn):** Lượt 1 **22/25 (88%)** → Lượt 2 **24/27 (89%)**, `tu_choi` **5/5 (100%)**, chấm chéo 2 thành viên khớp **5/5** — xem [eval/README.md](eval/README.md) & [eval/report.md](eval/report.md).
- **Chi phí khi dùng thật (50 phiên mô phỏng, Claude Haiku 5.5):** **$0,00068 / task thành công** (~$0,035 / đề 22 câu gồm cả bước tách đề + hình; kịch bản cơ sở 300 người nạp: ~$50/tháng chỉ phần kiểm duyệt, ~$150/tháng gồm tách đề + hình; phía học sinh đấu PvP tốn **$0** chi phí AI) — xem [cost/cost-estimate.md](cost/cost-estimate.md).
- **Slide & Video demo dự phòng:** [demo-slides.pdf](demo-slides.pdf) · Video demo: https://youtu.be/GBEMYg-OBIQ

---

## Chạy trong 3 phút

Yêu cầu **Python 3.10 trở lên**. Bản dòng lệnh và bộ kiểm thử khung (`run.py`, `eval`, `simulate`) chỉ dùng thư viện chuẩn của Python, **không cần `pip install`**.

### 1. Tạo file `.env` để nối model thật
```powershell
copy .env.example .env      # macOS/Linux: cp .env.example .env
```
Điền 3 biến trong `.env` (file này nằm trong `.gitignore`, **không commit**):
```env
MODEL_PROVIDER=openrouter
MODEL_NAME=anthropic/claude-haiku-5.5
API_KEY=<OpenRouter API key của bạn>
```
*(Chưa điền `.env` thì bản dòng lệnh chạy ở chế độ giả `fake`, token = 0. Chi tiết: [docs/connect-model.md](docs/connect-model.md).)*

### 2. Chạy bản dòng lệnh & kiểm thử khung
```powershell
python run.py                                      # chạy bản chạy thử dòng lệnh (nhập câu hỏi trực tiếp)
python run.py check                                # kiểm TEAMS.md, eval/metric_spec.yaml, eval/benchmark.csv
python run.py eval --try                           # thử nối model trên 3 câu đầu
python run.py eval                                 # chạy trọn bộ 27 câu thử → eval/run-N.csv + traces/run-N.jsonl
python run.py score eval/run-2.csv                 # tính % đạt lượt 2
python run.py simulate --rate-from eval/run-2.csv  # mô phỏng chi phí 50 phiên → cost/simulate-N.csv
```
*(Hướng dẫn chạy test chi tiết từng nhánh kèm 4 câu mẫu copy-paste: [docs/huong-dan-chay-test.md](docs/huong-dan-chay-test.md).)*

### 3. Chạy bản Web Demo đầy đủ (nạp đề PDF/DOCX, duyệt câu, test xếp hạng, PvP)
```powershell
python -m pip install -r requirements.txt   # tuỳ chọn: cài pymupdf để cắt hình từ đề PDF
python codebase/seed_demo.py                # tạo tài khoản demo (2 giáo viên, 7 học sinh nhiều mức Elo)
python codebase/web.py                      # mở http://localhost:8000
```
- Hướng dẫn kịch bản demo 2 phút & chi tiết web: [docs/demo.md](docs/demo.md)
- Danh sách tài khoản & mật khẩu demo (`mathduel2026`): [docs/demo-accounts.md](docs/demo-accounts.md)

### 4. Tái tạo số liệu bằng chứng pain
```powershell
python evidence/count_reviews.py          # đếm lại 120 review Google Play → 24/120 (20.0%)
python evidence/survey/count_survey.py    # đếm lại khảo sát thật n=20 lớp 12 → 18/20 (90.0%)
```

---

## Bản chạy thử — cấu trúc code

| File | Vai trò |
|---|---|
| `codebase/agent.py` | `answer(text, attachments=None)` — workflow cố định 5 bước + cổng chặn rủi ro cứng khớp `spec.md` §4 |
| `codebase/tools.py` | 4 công cụ `@tool`: `validate_question_structure`, `check_duplicate`, `lookup_curriculum`, `flag_for_review` |
| `codebase/ai.py` | `call_model(system, user)` — gọi OpenRouter (`anthropic/claude-haiku-5.5`), đọc token thật từ `usage` |
| `codebase/exam_import.py` | Tách đề `.pdf` / `.docx` (giữ ảnh Word, cắt hình PDF bằng PyMuPDF) rồi đẩy từng câu qua `agent.answer()` |
| `codebase/web.py`, `web_index.html`, `store.py`, `game.py`, `solution.py`, `seed_demo.py` | Web demo đầy đủ quanh lõi AI: nạp đề, duyệt câu, test xếp hạng 10 câu thích ứng, PvP 1v1, tự luyện tập, lời giải & bảng xếp hạng |

---

## Phần nào thật, phần nào giả

| Thành phần | Thật / Giả | Ghi chú |
|---|---|---|
| Lời gọi AI ở quyết định trung tâm (`codebase/ai.py`, `agent.py`) | **Thật** | Model `anthropic/claude-haiku-5.5` qua OpenRouter; đo token thật từ API `usage` (chế độ `fake` vẫn giữ khi chưa có `.env`) |
| Workflow kiểm cấu trúc, lọc trùng, tra khung Toán THPT (`data/curriculum_thpt.json`), tách & cắt hình PDF/DOCX | **Thật** | Chạy trực tiếp trên đề thật (thử với đề THPT 2025 mã 0101 và đề THPT Ngô Sĩ Liên cắt đúng 7/7 hình) |
| Bằng chứng pain (`evidence/reviews_labeled.csv`, `evidence/survey/results.csv`) | **Thật** | 120 review công khai thật trên Google Play + 25 phiếu Google Form thật (lọc `n = 20` lớp 12), có script chạy lại |
| Web demo (đăng nhập PBKDF2-SHA256, SQLite, duyệt câu, test xếp hạng, PvP, tự luyện) | **Thật (chạy cục bộ)** | Chạy thật trên `http://localhost:8000`; chưa triển khai public/HTTPS; trận PvP lưu trong RAM |
| Ngân hàng seed lọc trùng (`data/question_bank_seed.json`), đề mẫu (`data/demo/`), tài khoản demo (`codebase/seed_demo.py`) | **Giả lập có seed (`synthetic`)** | Dùng để kiểm thử và demo nhanh, **không** tính là bằng chứng pain; chi tiết trong `data/DATA_CARD.md` |

---

## Dùng AI vào việc gì

Nhóm dùng coding agent (Claude / Codex / Antigravity) để hỗ trợ dựng khung workflow, giao diện web demo, script đếm bằng chứng, rà lỗi rubric và chạy nháp cột `pass`. Toàn bộ quyết định sản phẩm, chốt chuẩn "đạt" CP2, thu thập 120 review Google Play + 25 phiếu khảo sát thật, chấm chéo độc lập 5/5 output (Lê Thị Ly & Hoàng Ngọc Hiệu), kiểm tra toán học câu thử và rà soát slide/code trước khi commit đều do thành viên nhóm thực hiện và chịu trách nhiệm. Chi tiết xem [docs/ai-usage.md](docs/ai-usage.md) và [AGENTS.md](AGENTS.md).

---

## Bảy hạng mục bắt buộc — nằm ở file nào

| # | Hạng mục | File |
|---|---|---|
| 1 | Bằng chứng pain (2 nguồn đạt ngưỡng + 13 trích dẫn) | [evidence/summary.md](evidence/summary.md) · [evidence/data-mining.md](evidence/data-mining.md) · [evidence/survey/results.csv](evidence/survey/results.csv) |
| 2 | Impact có số | [spec.md](spec.md) §2 |
| 3 | Thiết kế giải pháp AI | [spec.md](spec.md) §4–§6 |
| 4 | Bản chạy thử làm trọn lát cắt (CLI + Web Demo) | [codebase/](codebase/) · hướng dẫn chạy ở mục "Chạy trong 3 phút" |
| 5 | Định nghĩa "tốt" + bộ 27 câu thử + Lượt 1 → Lượt 2 | [data/DATA_CARD.md](data/DATA_CARD.md) · [eval/metric_spec.yaml](eval/metric_spec.yaml) · [eval/benchmark.csv](eval/benchmark.csv) · [eval/report.md](eval/report.md) · [eval/README.md](eval/README.md) |
| 6 | Mô phỏng chi phí khi dùng thật (50 phiên, 3 kịch bản, 2 model) | [cost/personas.yaml](cost/personas.yaml) · [cost/simulate-1.csv](cost/simulate-1.csv) · [cost/cost-estimate.md](cost/cost-estimate.md) |
| 7 | Slide PDF + demo + video dự phòng | [demo-slides.pdf](demo-slides.pdf) · Video dự phòng: https://youtu.be/GBEMYg-OBIQ |
| + | *Bonus:* người dùng thử | [validation/log.md](validation/log.md) |
