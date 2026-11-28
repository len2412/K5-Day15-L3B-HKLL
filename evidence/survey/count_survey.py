"""Script đếm tự động kết quả khảo sát học sinh lớp 12 từ evidence/survey/results.csv.

Cách chạy (từ thư mục gốc repo):
    python evidence/survey/count_survey.py

Lọc đúng đối tượng ở Câu 1 ("Lớp 12 (ôn thi tốt nghiệp THPT)") làm mẫu số n,
in bảng x/n và % cho từng câu hỏi và danh sách trích dẫn nguyên văn Câu 9.
"""
import csv
import os
import sys
from collections import Counter

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "results.csv")


def main():
    with open(CSV_PATH, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    total = len(rows)
    g12 = [r for r in rows if "Lớp 12" in (r.get("lop") or "")]
    n = len(g12)
    print(f"Tổng số phiếu thu được: {total} · Phiếu đúng đối tượng Lớp 12 (mẫu số n): {n} · Lọc bỏ ngoài đối tượng: {total - n}")
    if not n:
        return 0

    def show_single(title, col):
        print(f"\n[{title}]")
        c = Counter((r.get(col) or "").strip() for r in g12)
        for k, v in c.most_common():
            print(f"  - {k or '(trống)'}: {v}/{n} ({100.0 * v / n:.1f}%)")

    def show_multi(title, col):
        print(f"\n[{title} — chọn nhiều]")
        c = Counter()
        for r in g12:
            parts = [p.strip() for p in (r.get(col) or "").split(";") if p.strip()]
            for p in parts:
                c[p] += 1
        for k, v in c.most_common():
            print(f"  - {k}: {v}/{n} ({100.0 * v / n:.1f}%)")

    show_single("Câu 2: Số đề tự làm / tuần", "so_de_tuan")
    show_single("Câu 3: Lần tự luyện gần nhất", "lan_gan_nhat")
    show_multi("Câu 4: Nguồn lấy đề", "nguon_de")
    show_single("Câu 5: Số lần bỏ dở đề trong 1 tháng qua", "bo_do_thang")

    ever_quit = sum(1 for r in g12 if (r.get("bo_do_thang") or "").strip() != "Chưa bao giờ")
    print(f"  => Từng bỏ dở >=1 đề trong 1 tháng qua: {ever_quit}/{n} ({100.0 * ever_quit / n:.1f}%)")

    show_multi("Câu 6: Nguyên nhân bỏ dở / thấy nản", "nguyen_nhan")
    lech_suc = sum(
        1 for r in g12
        if "Đề quá khó" in (r.get("nguyen_nhan") or "") or "Đề quá dễ" in (r.get("nguyen_nhan") or "")
    )
    print(f"  => Gặp đề lệch sức (quá khó hoặc quá dễ): {lech_suc}/{n} ({100.0 * lech_suc / n:.1f}%)")

    show_single("Câu 7: Có nêu chắc 2 chủ đề hay mất điểm?", "biet_chu_de_yeu")
    not_sure = sum(1 for r in g12 if (r.get("biet_chu_de_yeu") or "").strip() != "Biết rõ và có ghi chép")
    either_q5_q7 = sum(
        1 for r in g12
        if (r.get("bo_do_thang") or "").strip() != "Chưa bao giờ"
        or (r.get("biet_chu_de_yeu") or "").strip() != "Biết rõ và có ghi chép"
    )
    print(f"  => Chưa nêu chắc 2 chủ đề yếu: {not_sure}/{n} ({100.0 * not_sure / n:.1f}%)")
    print(f"  => Bỏ dở đề HOẶC chưa nêu chắc 2 chủ đề yếu (tiêu chí giả thuyết): {either_q5_q7}/{n} ({100.0 * either_q5_q7 / n:.1f}%)")

    show_single("Câu 8: Gặp câu sai đáp án / thiếu hình / lệch cấu trúc 2025", "gap_loi_de")
    ever_err = sum(1 for r in g12 if "Gặp" in (r.get("gap_loi_de") or ""))
    print(f"  => Từng gặp câu lỗi đề / sai đáp án trong 1 tháng qua: {ever_err}/{n} ({100.0 * ever_err / n:.1f}%)")

    print("\n[Câu 9: Trích dẫn nguyên văn]")
    for r in g12:
        q9 = (r.get("kho_chiu_nhat") or "").strip()
        if q9:
            print(f"  - {r['response_id']}: \"{q9}\"")
    return 0


if __name__ == "__main__":
    sys.exit(main())
