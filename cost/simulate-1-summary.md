# Tóm tắt mô phỏng simulate-1@20261127-232958

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| giao_vien_it | 25 | 1 | 3316 | 536 | 0.9 | 3.1 |
| giao_vien_vua | 22 | 1 | 3599 | 550 | 1.0 | 3.2 |
| cong_tac_vien_nhieu | 3 | 1 | 2415 | 302 | 0.7 | 2.7 |

Tỉ lệ đạt dùng để tính: 24/27 (89%) — lượt run-2@20261127-232703

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-2.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (50 người) | Chi phí / tháng — cơ sở (300 người) | Chi phí / tháng — cao (2.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| anthropic/claude-haiku-5.5 (vào 0.1 · ra 0.5 $/1M) | $0.00060 | $0.00068 | $0.00068 | $8.33 | $49.96 | $333.10 | $0.1665 |
| claude-sonnet-5.5 (vào 2.0 · ra 10.0 $/1M) | $0.0121 | $0.0136 | $0.0136 | $166.55 | $999.29 | $6,661.90 | $3.33 |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.0) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: anthropic/claude-haiku-5.5. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.
