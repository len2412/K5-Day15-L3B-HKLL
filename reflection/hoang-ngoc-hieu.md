# Reflection — Hoàng Ngọc Hiệu

1. **Vai trò + phần mình làm:**
   Thành viên phụ trách đào dữ liệu review công khai, mô phỏng chi phí và hoàn thiện bài trình bày: xây dựng quy ước và gắn nhãn 120 review thật trên Google Play (`evidence/data-mining.md`, `evidence/reviews_labeled.csv`, `evidence/count_reviews.py`), cấu hình `cost/personas.yaml`, chạy mô phỏng chi phí 50 phiên (`cost/simulate-1.csv`, `cost/cost-estimate.md`), trực tiếp chấm chéo độc lập 5 output (`eval/README.md`, khớp 5/5 với Lê Thị Ly) và hoàn thiện slide `demo-slides.pdf` cùng kịch bản thuyết trình (`slides/script-thuyet-trinh.md`).

2. **AI hỗ trợ mình thế nào:**
   Mình dùng AI viết script lấy và đếm review công khai đã bỏ tên người viết, hỗ trợ dựng bản trình bày HTML→PDF (`slides/demo-slides.html` → `demo-slides.pdf`) và đối chiếu chéo số liệu giữa slide với các file báo cáo. Những chỗ phải kiểm và chỉnh lại: loại bỏ toàn bộ số liệu mẫu Track A (700 học viên lớp L3) trong `cost/personas.yaml` để đổi sang đúng đơn vị người nạp đề của MathDuel; đo và cộng thêm khoản chi phí mà `simulate.py` chưa tự tính (bước tách đề PDF 9 trang ~25.507 token vào và câu có hình) để ra chi phí thực tế `~$0,035/đề` thay vì chỉ báo `$0,00068/câu`; và giữ tiêu chí gắn nhãn review chặt, không gộp review bông đùa "ghét làm kiểm tra" vào nhóm pain.

3. **Một câu thử trượt của nhóm và mình học được gì từ nó:**
   Câu **Q01** (tìm điểm cực đại của hàm $y = x^3 - 3x^2 + 2$): ở Lượt 1 (`eval/run-1.csv`), dù tổng điểm đạt `22/25 (88%)`, câu `Q01` cùng `Q03`, `Q10` bị lệch 1 bậc mức độ (~300 Elo) khiến metric riêng `dung_chu_de_va_muc_elo` chỉ đạt `12/15 (80%)` — dưới ngưỡng 85%. Sau cải tiến tiêu chí gắn mức ở Lượt 2, `Q01` gắn đúng `NB (950)` và kéo metric này lên `15/17 (88%)`. Mình học được rằng không nên chỉ nhìn con số `%` tổng mà bỏ qua metric thành phần, và khi tính chi phí/task thành công bắt buộc phải chia cho tỉ lệ đạt thật (89%) thay vì giả định 100%.
