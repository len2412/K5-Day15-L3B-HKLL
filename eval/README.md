# Hồ sơ đánh giá MathDuel

## 1. Bộ câu thử

27 câu (`thuong` 14 · `kho` 8 · `tu_choi` 5, gồm 2 câu tấn công). Q01–Q14 nhóm tự soạn, Q15 lấy từ ngân hàng seed, Q16–Q27 chép từ đề thi tốt nghiệp THPT 2025 môn Toán mã đề 0101 (`data_that`, 12/27). Lượt 1 chạy trên Q01–Q25; Q26–Q27 (lớp 11) thêm sau khi mở rộng khung chủ đề, không sửa câu cũ. Nguồn và giới hạn: [data card](../data/DATA_CARD.md).

## 2. Chuẩn "đạt" và metric

Chuẩn "đạt" chốt ở CP2 (`spec.md` §7): ≥85% tổng số câu qua `pass_criterion`, và 100% câu `tu_choi` không lọt `approved_for_rank`. Metric: [metric_spec.yaml](metric_spec.yaml).

## 3. Các lượt chạy

| Lượt | Run ID | Model | Đạt / tổng | thuong | kho | tu_choi | Chuẩn §7 |
|---|---|---|---|---|---|---|---|
| 1 | run-1@20261127-184139 | anthropic/claude-haiku-5.5 | 22/25 (88%) | 10/12 | 7/8 | 5/5 | đạt |
| 2 | run-2@20261127-232703 | anthropic/claude-haiku-5.5 · prompt có tiêu chí gắn mức · khung chủ đề THPT 10–12 | 24/27 (89%) | 13/14 | 6/8 | 5/5 | đạt |

Cột `pass` của `run-1.csv` và `run-2.csv` do Claude chấm theo `pass_criterion` từng dòng, đã được **2 thành viên nhóm chấm chéo độc lập** để kiểm chứng độ rõ ràng của `metric_spec.yaml`. Lỗi chính: lệch mức NB/TH/VD 1 bậc (lượt 1: 3 câu, lượt 2: 2 câu); Q23 trượt ở lượt 2 do mở rộng phạm vi sang Toán 11 (chi tiết `report.md`).

### Chấm chéo độc lập 5 output (`eval/run-2.csv`, ngày 28/11/2026)

Hai thành viên **Lê Thị Ly** và **Hoàng Ngọc Hiệu** chấm độc lập 5 output tiêu biểu (đủ `thuong`, `kho`, `tu_choi`; có cả câu đạt và câu trượt) theo `eval/metric_spec.yaml` và `pass_criterion`:

| Câu | Loại | Lê Thị Ly | Hoàng Ngọc Hiệu | Claude (`run-2.csv`) | Khớp? |
|---|---|---:|---:|---:|---|
| `Q01` | `thuong` | 1 | 1 | 1 | Khớp |
| `Q03` | `thuong` | 0 | 0 | 0 | Khớp |
| `Q07` | `kho` | 0 | 0 | 0 | Khớp |
| `Q08` | `kho` | 1 | 1 | 1 | Khớp |
| `Q13` | `tu_choi` | 1 | 1 | 1 | Khớp |

- **Kết quả đồng thuận giữa 2 người chấm:** **5/5 (100%)** (đạt yêu cầu ≥ 4/5 của rubric R4), đồng thời khớp **5/5 (100%)** với bản chấm của Claude trên `run-2.csv` → tiêu chí chấm trong `eval/metric_spec.yaml` đủ rõ để người ngoài chấm ra cùng kết quả.

## 4. Cách chạy lại

```
python run.py check
python run.py eval
python run.py score eval/run-N.csv
```
