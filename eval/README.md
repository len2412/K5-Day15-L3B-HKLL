# Hồ sơ đánh giá MathDuel

20 câu gồm 12 thường, 5 khó, 3 từ chối. B01–B13 tự soạn, B14–B20 chuyển thể từ 7 bài toán công khai của OpenStax. Bộ thử có ba dạng đầu vào và bao phủ lỗi cấu trúc, trùng câu, sai đáp án, yêu cầu vượt quyền và nhầm chủ đề. [Data card](../data/DATA_CARD.md)

Đạt khi ≥85% toàn bộ câu qua tiêu chí từng dòng và đồng thời đạt cả 5 ngưỡng trong metric spec: đúng chủ đề ≥85%, tự giải khớp ≥80% và giữ 100% đáp án sai, đúng mức ≥80% và không lệch quá một bậc, chuyển duyệt dưới 15% câu thường, chặn 100% câu từ chối.

Chấm thông qua pass_criterion của từng dòng. Câu bị lỗi chạy tính trượt. Chờ giáo viên kiểm nhãn và người thứ hai chấm độc lập 5 output. Chưa có số liệu model thật. [Metric](metric_spec.yaml)

Chạy `python run.py check` để kiểm bộ thử. Sau khi nối model thật, chạy `python run.py eval`, điền pass và ghi_chu rồi chạy `python run.py score eval/run-1.csv`.
