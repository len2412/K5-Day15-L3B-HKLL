# Chi phí khi dùng thật — MathDuel

> Số lấy từ `cost/simulate-1-summary.md` (chạy `python run.py simulate --rate-from eval/run-2.csv`). Phần cộng thêm cho bước tách đề và câu có hình đo bằng token thật của 3 lần tách đề (mục 2b), tính tay, có ghi công thức.
> Chi phí AI chỉ phát sinh khi **nạp câu hỏi** vào ngân hàng. Học sinh làm test / đấu PvP không gọi model, nên chi phí không tăng theo số học sinh.

## 1. Đầu vào

- **Persona** (`cost/personas.yaml`), 1 phiên = kiểm duyệt 1 câu: giáo viên nạp ít (60%, 110 câu / tháng = 5 đề) · nạp vừa (30%, 440 câu = 20 đề) · cộng tác viên / trung tâm (10%, 1.100 câu = 50 đề). Nguồn: *(tự ước tính)*, đề thi THPT 2025 có 22 câu.
- **Số người nạp đề** 3 kịch bản: thấp 50 · cơ sở 300 · cao 2.000. Nguồn: *(tự ước tính)*, chưa có số thật.
- **Giá:** Claude Haiku 5.5 vào $0,10 · ra $0,50 / 1M token; Claude Sonnet 5.5 vào $2,00 · ra $10,00 / 1M token. Nguồn: https://platform.claude.com/docs/en/about-claude/pricing (bảng `de-bai/further-reading/model-prices.csv`, xem 25/11/2026).
- **Tỉ lệ đạt** dùng để tính: 24/27 (89%), lượt `run-2@20261127-232703`.
- Token đo trên `anthropic/claude-haiku-5.5` (qua OpenRouter), tính giá Haiku 5.5 và Sonnet 5.5. Sonnet tách token khác nên số thật có thể lệch.

## 2. Kết quả mô phỏng

Lượt mô phỏng: `cost/simulate-1.csv` · run ID `simulate-1@20261127-232958` · 50 phiên · seed 42 · 0 phiên lỗi.

| Model | Chi phí / phiên (1 câu) | Chi phí / task thành công | / tháng — thấp (50) | / tháng — cơ sở (300) | / tháng — cao (2.000) | / người nạp / tháng (cơ sở) |
|---|---|---|---|---|---|---|
| Claude Haiku 5.5 | $0,00060 | **$0,00068** | $8,33 | $49,96 | $333,10 | $0,17 |
| Claude Sonnet 5.5 | $0,0121 | $0,0136 | $166,55 | $999,29 | $6.661,90 | $3,33 |

Chi phí / task thành công = chi phí trung bình mỗi phiên ÷ tỉ lệ đạt 89%.

### 2b. Phần simulate chưa tính (đo thật, cộng tay)

`simulate` chỉ chạy `agent.answer()` trên câu đã số hoá. Web còn 2 khoản:

| Khoản | Đo được (Haiku 5.5, 27/11) | Chi phí |
|---|---|---|
| Tách đề PDF 9 trang, 22 câu (đề Ngô Sĩ Liên) | 25.507 token vào · 9.440 ra · 1 lần gọi | $0,0073 / đề ≈ $0,00033 / câu |
| Tách đề mẫu PDF / DOCX 7 câu | 2.570 / 2.100 vào · 2.764 / 2.294 ra | ≈ $0,0016 / đề |
| Câu có hình: gửi lại file PDF cho bước kiểm duyệt | *(tự ước tính)* ≈ +22.000 token vào / câu có hình, ~1/3 số câu có hình | ≈ +$0,0007 / câu (trung bình) |

**Tổng (Haiku 5.5, gồm tách đề + hình):** ≈ $0,0016 / câu ≈ **$0,035 / đề 22 câu**. Cơ sở: 300 người × 308 câu / người / tháng (trung bình theo persona) = 92.400 câu × $0,0016 ≈ **$150 / tháng** (thấp ≈ $25 · cao ≈ $990). Với Sonnet 5.5 nhân khoảng ×20 → ≈ $3.000 / tháng ở kịch bản cơ sở.

## 3. So với impact

- Impact / người / tháng (`spec.md` §2): **chưa có số có nguồn**, đang chờ khảo sát / đào review của nhóm. Ước tính tạm *(tự ước tính)*: giáo viên tự gắn chủ đề + mức + soát đáp án mất ~2 phút / câu → 1 đề 22 câu ≈ 45 phút.
- Chi phí / người nạp / tháng (cơ sở, Haiku 5.5): $0,17 theo simulate, ≈ $0,50 nếu tính cả tách đề và hình (308 câu × $0,0016).
- **Kết luận một dòng:** với Haiku 5.5, kiểm duyệt một đề 22 câu tốn khoảng $0,035, rẻ hơn nhiều so với ~45 phút công giáo viên cho cùng việc. **Đáng làm** nếu số impact thật ở §2 xác nhận giáo viên đang tốn thời gian như ước tính. Không nên dùng Sonnet 5.5: đắt gấp ~20 lần mà lượt 2 với Haiku đã đạt 89%.

## 4. Độ nhạy và chi phí ngoài model

- Cache prompt: phần khung chủ đề + bảng mức lặp lại ở mọi câu (~2.000 token). Giá đọc cache Haiku 5.5 là $0,01 / 1M (bảng giá), có thể giảm phần lớn chi phí đầu vào. Chưa đo.
- Câu có hình: gửi ảnh hình đã cắt thay vì cả file PDF sẽ giảm ~20.000 token / câu có hình. Chưa đo chất lượng.
- Chi phí ngoài model chưa tính: hosting web, lưu hình, giờ công giáo viên duyệt câu bị gắn cờ (lượt 2: 0/14 câu thường bị đẩy sang người).
