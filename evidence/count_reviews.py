"""Script đếm tự động review công khai Google Play cho evidence/data-mining.md.

Cách chạy (từ thư mục gốc repo):
    python evidence/count_reviews.py

Đọc file evidence/reviews_labeled.csv (đã bỏ tên người viết, mỗi trích dẫn <= 2 câu).
In ra bảng x/N và % theo từng nhãn (L1..L4, L0) và tổng review liên quan pain (L1 U L2 U L3)
để người ngoài chạy lại ra đúng cùng con số (rubric R1).
"""
import csv
import os
import sys

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "reviews_labeled.csv")

VALID_LABELS = [
    "L1_sai_dap_an_loi_de",
    "L2_lech_suc_thieu_phan_loai",
    "L3_lech_chuong_trinh_2018",
    "L4_khac_ky_thuat_quang_cao",
    "L0_khen_chung",
]
PAIN_LABELS = {
    "L1_sai_dap_an_loi_de",
    "L2_lech_suc_thieu_phan_loai",
    "L3_lech_chuong_trinh_2018",
}


def main():
    if not os.path.exists(CSV_PATH):
        sys.exit("Không tìm thấy file: %s" % CSV_PATH)

    with open(CSV_PATH, encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f) if any((v or "").strip() for v in r.values())]

    n = len(rows)
    if n == 0:
        print("File evidence/reviews_labeled.csv hiện chưa có dòng review nào (N = 0).")
        print("Hãy điền >= 60 review công khai từ Google Play (bỏ tên người viết, trích <= 2 câu) rồi chạy lại.")
        return 0

    counts = {lb: 0 for lb in VALID_LABELS}
    unknown = {}
    pain_rows = 0

    for r in rows:
        raw = (r.get("label") or "").strip()
        # Cho phép gắn nhiều nhãn ngăn cách bằng dấu ; hoặc |
        labels = [x.strip() for x in raw.replace("|", ";").split(";") if x.strip()]
        has_pain = False
        for lb in labels:
            if lb in counts:
                counts[lb] += 1
                if lb in PAIN_LABELS:
                    has_pain = True
            else:
                unknown[lb] = unknown.get(lb, 0) + 1
        if has_pain:
            pain_rows += 1

    print("Tổng số review đã đọc và gắn nhãn (mẫu số N): %d" % n)
    print()
    print("| Nhãn vấn đề | x / N | % |")
    print("|---|---|---|")
    for lb in VALID_LABELS:
        x = counts[lb]
        print("| `%s` | %d / %d | %.1f%% |" % (lb, x, n, 100.0 * x / n))
    print("| **Tổng review liên quan pain (`L1` ∪ `L2` ∪ `L3`)** | **%d / %d** | **%.1f%%** |"
          % (pain_rows, n, 100.0 * pain_rows / n))

    if unknown:
        print("\n⚠️ Có nhãn ngoài danh mục chuẩn:", unknown)
    return 0


if __name__ == "__main__":
    sys.exit(main())
