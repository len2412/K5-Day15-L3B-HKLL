# Tổng hợp bằng chứng pain (Nhóm HKLL · Track F · MathDuel)

> Tại **CP2 (19:30 Thứ Sáu 27/11)**, nhóm đã chốt giả thuyết (`evidence/hypothesis.md`), quy ước đào review Google Play (`evidence/data-mining.md`) và bộ 9 câu khảo sát (`evidence/survey/questions.md`). Nhóm dự kiến thu thập từ tối 27/11 để tổng hợp trước **CP3 (10:00 Thứ Bảy 28/11)**. Cập nhật 28/11 có link Google Form trong [lời mời khảo sát](survey/questions.md).

## 1. Nguồn đã dùng / đang triển khai

| Nguồn | Trạng thái CP2 | Đạt ngưỡng? | File |
|---|---|---|---|
| Đào data: Review công khai app luyện đề Toán THPT trên Google Play (N ≥ 60) | Đã chốt quy ước & bộ nhãn; đang thu thập (Hoàng Ngọc Hiệu) | ☐ *(chốt trước CP3)* | `evidence/data-mining.md` |
| Khảo sát: Google Form học sinh lớp 12 (n ≥ 20, ngoài nhóm) | Đã chốt bộ 9 câu hỏi hành vi, dự kiến gửi tối 27/11 (Nguyễn Văn Lên) | ✅ Đủ 20 phản hồi hợp lệ | [Google Form](https://docs.google.com/forms/d/e/1FAIpQLSf_CMryWWCvAt_-I-6_KBf3epRKNv_AhNkTdBnhojLUArc7Zg/viewform) |
| Phỏng vấn (bổ sung nếu hẹn được ≥3 học sinh lớp 12) | Tuỳ chọn bổ sung | ☐ | `evidence/interviews/` |

## 2. Số chính *(điền số thật trước CP3 — không ước đoán)*

- Đào review Google Play: *(chưa có số — cập nhật trước CP3)*
- Khảo sát học sinh lớp 12: Đã có link Form. Repo có CSV phản hồi thực tế để xác nhận số mẫu.

## 3. ≥5 trích dẫn hoặc ví dụ nguyên văn *(cập nhật trước CP3, có nguồn, bỏ tên)*

1. *(cập nhật từ review công khai và câu 9 khảo sát trước CP3)*
2.
3.
4.
5.

## 4. Các nguồn có khớp nhau không *(cập nhật trước CP3)*

- Review Google Play nói __; khảo sát học sinh lớp 12 nói __. Khớp / lệch ở đâu, vì sao: __

## 5. Kết luận *(cập nhật trước CP3)*

- Giả thuyết ở `evidence/hypothesis.md`: *(đánh giá sau khi có số thật)*

## Demo khảo sát bằng dữ liệu mô phỏng

Toàn bộ 22 dòng và các câu trả lời dưới đây do AI tạo để chạy thử phần tổng hợp. Bộ mẫu gồm 20 phản hồi lớp 12 giả lập và 2 phản hồi ngoài đối tượng để thử bước lọc Câu 1. [Tải CSV mô phỏng](survey/results-synthetic.csv)

| Chỉ số trong bản demo | Kết quả mô phỏng |
|---|---:|
| Tự làm trung bình 1–2 đề mỗi tuần (Câu 2) | 10/20 (50%) |
| Từng bỏ dở ít nhất một đề trong tháng qua (Câu 5) | 9/20 (45%) |
| Chưa nêu chắc hai chủ đề hay mất điểm (Câu 7) | 11/20 (55%) |
| Thỏa ít nhất một trong hai điều kiện trên (Câu 5 hoặc Câu 7) | 14/20 (70%) |
| Từng gặp đề sai đáp án, thiếu hình hoặc lệch cấu trúc thi 2025 (Câu 8) | 9/20 (45%) |

Có 6 dòng thỏa cả hai điều kiện ở Câu 5 và Câu 7, nên phép tính là 9 + 11 − 6 = 14. Mức 70% cho thấy cách hiển thị khi số liệu mô phỏng vượt mốc 60%. Giả thuyết vẫn chờ dữ liệu khảo sát thực tế.

**Năm ví dụ phản hồi mô phỏng ở Câu 9**

1. `SIM-01` — “Em kẹt ở hai câu hình rồi dừng. Lúc xem lại em vẫn không biết nên ôn phần nào trước.”
2. `SIM-04` — “App báo sai nhưng em đối chiếu lại với đáp án thầy gửi thì thấy đáp án của app khác.”
3. `SIM-05` — “Em mất khá lâu tìm một đề vừa sức. Vào làm thì phần cuối toàn câu em chưa ôn.”
4. `SIM-11` — “File PDF bị mất hình ở một câu nên em phải tìm bản khác mới làm tiếp.”
5. `SIM-16` — “Đang làm thì em phải dừng để học môn khác. Hôm sau em quên quay lại làm nốt.”

## Lịch triển khai thu thập bằng chứng (cho CP2)

| Nguồn / Vai | Thời gian thực hiện | Người phụ trách | Đã xong? |
|---|---|---|---|
| Đào ≥60 review công khai Google Play (Ôn Luyện, VietJack, Lời Giải Hay) | 19:30–22:00 Thứ Sáu 27/11 | Hoàng Ngọc Hiệu | Đang làm |
| Gửi Google Form khảo sát ≥20 học sinh lớp 12 (người quen, em họ, nhóm ôn thi 12) | 19:30 Thứ Sáu 27/11 → 09:00 Thứ Bảy 28/11 | Nguyễn Văn Lên | Có link, xác nhận đã gửi |
| Tổng hợp đối chiếu 2 nguồn vào `evidence/summary.md` & `spec.md §1–§2` | 09:00–09:45 Thứ Bảy 28/11 | Cả nhóm | Chưa |
