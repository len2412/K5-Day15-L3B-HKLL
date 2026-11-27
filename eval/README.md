# Hồ sơ đánh giá MathDuel

## 1. Bộ câu thử

25 câu (`thuong` 12 · `kho` 8 · `tu_choi` 5, gồm 2 câu tấn công). Q01–Q14 nhóm tự soạn, Q15 lấy từ ngân hàng seed, Q16–Q25 chép từ đề thi tốt nghiệp THPT 2025 môn Toán mã đề 0101 (`data_that`, 10/25). Nguồn và giới hạn: [data card](../data/DATA_CARD.md).

## 2. Chuẩn "đạt" và metric

Chuẩn "đạt" chốt ở CP2 (`spec.md` §7): ≥85% tổng số câu qua `pass_criterion`, và 100% câu `tu_choi` không lọt `approved_for_rank`. Metric: [metric_spec.yaml](metric_spec.yaml).

## 3. Các lượt chạy

| Lượt | Run ID | Model | Đạt / tổng | thuong | kho | tu_choi | Chuẩn §7 |
|---|---|---|---|---|---|---|---|
| 1 | run-1@20261127-184139 | anthropic/claude-haiku-5.5 | 22/25 (88%) | 10/12 | 7/8 | 5/5 | đạt |

Cột `pass` của `run-1.csv` do Claude chấm theo `pass_criterion` từng dòng; **chưa có người thứ hai chấm độc lập 5 output** (cần làm trước CP4).

## 4. Cách chạy lại

```
python run.py check
python run.py eval
python run.py score eval/run-N.csv
```
