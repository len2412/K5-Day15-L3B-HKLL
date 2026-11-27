# Đào data — review công khai app luyện đề Toán THPT trên Google Play

> Điền ở guide bước 1.2 (Track B–F: đào review công khai).
> Trạng thái tại **CP2 (19:30 Thứ Sáu 27/11)**: Đã chốt quy ước chọn mẫu, bảng nhãn và cách đếm **TRƯỚC khi đọc/đếm**; Hoàng Ngọc Hiệu phụ trách thu thập & gắn nhãn tối 27/11 → hoàn thiện số liệu trước **CP3 (10:00 Thứ Bảy 28/11)**.
> **Luật:** Không chép tên người viết review, trích tối đa 2 câu mỗi review, ghi link nguồn và ngày xem.

---

## 1. Cách đếm — viết TRƯỚC khi chạy

- **Data dùng:** Review công khai trên Google Play của 2–3 app luyện đề / ôn thi THPT môn Toán phổ biến tại Việt Nam (dự kiến: **Ôn Luyện**, **VietJack**, **Lời Giải Hay** hoặc **Thi THPT Quốc Gia - Toán**), ghi rõ link trang Google Play và ngày xem khi thu thập.
- **Cách chọn mẫu:** Lấy **N ≥ 60 review mới nhất** (ưu tiên trong năm 2025–2026 để sát chương trình GDPT 2018, ghi rõ mốc ngày từ `…` đến `…`; nếu lọc riêng mức 1–3 sao thì phải ghi rõ trong giới hạn mẫu).
- **Định nghĩa nhãn (gắn sau khi đọc thử 30 review đầu, dự kiến khung nhãn ban đầu):**
  - `L1_sai_dap_an_loi_de`: phàn nàn đề/đáp án sai, thiếu hình, lỗi công thức hoặc câu hỏi lỗi.
  - `L2_lech_suc_thieu_phan_loai`: phàn nàn đề quá khó/quá dễ, không lọc được theo chủ đề hoặc không biết mình yếu phần nào.
  - `L3_lech_chuong_trinh_2018`: phàn nàn đề cũ, không bám cấu trúc thi THPT 2025 (3 phần trắc nghiệm / đúng-sai / trả lời ngắn).
  - `L4_khac_ky_thuat_quang_cao`: phàn nàn lỗi app, quảng cáo, nạp tiền, không liên quan trực tiếp đến nội dung/chất lượng đề.
  - `L0_khen_chung`: review khen chung, không nêu vấn đề.
- **Mẫu số là gì:** `N` = tổng số review đã đọc và gắn nhãn trong bảng `evidence/reviews_labeled.csv` (bao gồm cả review không liên quan `L4` và review khen `L0`).
- **Script / công thức kiểm lại:** Sẽ lưu bảng gắn nhãn đã bỏ tên người viết tại `evidence/reviews_labeled.csv` kèm script đếm `evidence/count_reviews.py` để người ngoài chạy lại ra đúng `x/N` và `%`.

---

## 2. Đọc trước, đếm sau *(cập nhật trước CP3)*

*(Hoàng Ngọc Hiệu điền sau khi đọc 30 review đầu tiên — không điền trước khi đọc thật.)*
- Nguồn 1 (link + ngày xem): __
- Nguồn 2 (link + ngày xem): __
- Các kiểu vấn đề quan sát thấy thực tế:
  - __
  - __

---

## 3. Kết quả *(cập nhật trước CP3)*

| Nhãn vấn đề | x / N | % | Ghi chú |
|---|---|---|---|
| `L1_sai_dap_an_loi_de` | *(đang thu thập)* | | |
| `L2_lech_suc_thieu_phan_loai` | *(đang thu thập)* | | |
| `L3_lech_chuong_trinh_2018` | *(đang thu thập)* | | |
| Tổng review liên quan pain (`L1` ∪ `L2` ∪ `L3`) | *(đang thu thập)* | | |
| `L4_khac_ky_thuat_quang_cao` | *(đang thu thập)* | | |
| `L0_khen_chung` | *(đang thu thập)* | | |

---

## 4. ≥5 ví dụ nguyên văn *(cập nhật trước CP3 — trích tối đa 2 câu, bỏ tên người viết, ghi link + ngày xem)*

1. *(cập nhật từ `evidence/reviews_labeled.csv` trước CP3)*
2.
3.
4.
5.

---

## 5. Giới hạn của data

- Người viết review trên Google Play thường nghiêng về nhóm đang bức xúc (selection bias), nên tỉ lệ `%` trong review không đồng nhất với `%` của toàn bộ học sinh lớp 12.
- Review công khai cho biết người dùng **phàn nàn gì**, ít cho biết tần suất luyện đề / tháng hay thời gian mất mỗi lần.
- **Kiểm chứng chéo bằng:** Khảo sát Google Form ≥20 học sinh lớp 12 (`evidence/survey/questions.md`).
