"""Mini web MathDuel — kéo thả đề PDF / DOCX (có hình, có đáp án), AI tách từng câu rồi kiểm duyệt như agent.py.

Chạy:  python codebase/web.py      → mở http://localhost:8000
Chỉ dùng thư viện chuẩn. Model lấy từ .env như bản dòng lệnh (MODEL_PROVIDER=openrouter).

Luồng: file → exam_import.extract_questions (1 lần gọi model, chép + tách đề) → mỗi câu → agent.answer(line)
(5 bước cũ: kiểm cấu trúc → trùng → tra khung chủ đề → model gắn nhãn + tự giải → cổng chặn) → thẻ kết quả.
Không lưu file đề, không ghi vào ngân hàng câu: chỉ hiển thị đề xuất.
"""
import base64
import json
import os
import sys
import threading
import uuid
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from agent import answer  # noqa: E402
from exam_import import extract_questions  # noqa: E402

PORT = int(os.environ.get("PORT", "8000"))
MAX_BYTES = 15 * 1024 * 1024
JOBS = {}
FIGS = {}   # job_id → {chỉ số câu: [png bytes]} — hình gốc đã cắt của từng câu
RAW = {}    # job_id → các câu đã tách đủ trường (để xuất ngân hàng câu)
LOCK = threading.Lock()
POOL = ThreadPoolExecutor(max_workers=4)


def _check_one(line, attachments=None):
    try:
        return json.loads(answer(line, attachments)["output"])
    except Exception as e:  # lỗi mạng / model: báo trên thẻ, không làm hỏng cả đề
        return {"status": "error", "flag_reason": "%s: %s" % (type(e).__name__, e)}


def _run_job(job_id, filename, data):
    job = JOBS[job_id]
    try:
        qs = extract_questions(filename, data)
    except Exception as e:
        job.update(state="error", error=str(e))
        return
    with LOCK:
        FIGS[job_id] = {i: q.get("_figures") or [] for i, q in enumerate(qs)}
        RAW[job_id] = [{k: v for k, v in q.items() if not k.startswith("_")} for q in qs]
        job["questions"] = [{"so_cau": q.get("so_cau"), "phan": q.get("phan"), "co_hinh": bool(q.get("co_hinh")),
                             "so_hinh": len(FIGS[job_id][i]), "line": q["line"], "result": None}
                            for i, q in enumerate(qs)]
        job["state"] = "checking"

    def work(i):
        res = _check_one(job["questions"][i]["line"], qs[i].get("_attachments"))
        with LOCK:
            job["questions"][i]["result"] = res

    list(POOL.map(work, range(len(job["questions"]))))
    job["state"] = "done"


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        raw = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            with open(os.path.join(HERE, "web_index.html"), "rb") as f:
                return self._send(200, f.read(), "text/html; charset=utf-8")
        if self.path in ("/demo/de-mau.pdf", "/demo/de-mau.docx"):
            p = os.path.join(ROOT, "data", "demo", os.path.basename(self.path))
            with open(p, "rb") as f:
                return self._send(200, f.read(), "application/octet-stream")
        parts = self.path.strip("/").split("/")
        if len(parts) == 6 and parts[:2] == ["api", "jobs"] and parts[3] == "fig":  # /api/jobs/<id>/fig/<i>/<k>.png
            try:
                png = FIGS[parts[2]][int(parts[4])][int(parts[5].split(".")[0])]
            except (KeyError, IndexError, ValueError):
                return self._send(404, {"error": "không có hình"})
            return self._send(200, png, "image/png")
        if len(parts) == 4 and parts[:2] == ["api", "jobs"] and parts[3] == "export":
            return self._export(parts[2])
        if self.path.startswith("/api/jobs/"):
            job = JOBS.get(self.path.rsplit("/", 1)[-1])
            if not job:
                return self._send(404, {"error": "không có job"})
            with LOCK:
                return self._send(200, job)
        self._send(404, {"error": "không có trang này"})

    def _export(self, job_id):
        """Ngân hàng câu (JSON) để phần đề PvP dùng lại: chữ + phương án + đáp án + hình (PNG base64) + nhãn AI.
        Chỉ là bản đề xuất: câu chờ duyệt vẫn ghi rõ trạng thái, không tự đưa vào rank."""
        job, raw = JOBS.get(job_id), RAW.get(job_id)
        if not job or raw is None or job.get("state") != "done":
            return self._send(400, {"error": "đề chưa kiểm duyệt xong"})
        items = []
        for i, (q, view) in enumerate(zip(raw, job["questions"])):
            r = view.get("result") or {}
            items.append({
                "so_cau": q.get("so_cau"), "phan": q.get("phan"), "de": q.get("de"),
                "phuong_an": q.get("phuong_an") or {}, "dap_an": q.get("dap_an"),
                "hinh_png_base64": [base64.b64encode(b).decode("ascii") for b in FIGS[job_id].get(i, [])],
                "mo_ta_hinh": q.get("mo_ta_hinh") or "",
                "status": r.get("status"), "topic_code": r.get("topic_code"), "level": r.get("level"),
                "elo": r.get("elo"), "ai_answer": r.get("ai_answer"), "answer_match": r.get("answer_match"),
                "confidence": r.get("confidence"), "flag_reason": r.get("flag_reason", ""),
            })
        body = json.dumps({"nguon": job["filename"], "so_cau": len(items), "cau_hoi": items},
                          ensure_ascii=False, indent=1).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Disposition", 'attachment; filename="ngan-hang-cau.json"')
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        if n > MAX_BYTES * 2:
            return self._send(413, {"error": "file quá lớn (tối đa 15 MB)"})
        try:
            body = json.loads(self.rfile.read(n).decode("utf-8"))
        except ValueError:
            return self._send(400, {"error": "dữ liệu gửi lên không đúng"})
        if self.path == "/api/jobs":
            filename = body.get("filename") or ""
            try:
                data = base64.b64decode(body.get("data_b64") or "")
            except ValueError:
                return self._send(400, {"error": "file hỏng"})
            if not data or len(data) > MAX_BYTES:
                return self._send(400, {"error": "file rỗng hoặc quá 15 MB"})
            if not filename.lower().endswith((".pdf", ".docx")):
                return self._send(400, {"error": "chỉ nhận .pdf hoặc .docx"})
            job_id = uuid.uuid4().hex[:10]
            JOBS[job_id] = {"id": job_id, "filename": filename, "state": "extracting", "questions": [], "error": ""}
            threading.Thread(target=_run_job, args=(job_id, filename, data), daemon=True).start()
            return self._send(200, {"id": job_id})
        if self.path == "/api/check":
            line = (body.get("line") or "").strip()
            if not line:
                return self._send(400, {"error": "chưa có câu hỏi"})
            return self._send(200, {"line": line, "result": _check_one(line)})
        self._send(404, {"error": "không có API này"})


if __name__ == "__main__":
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print("MathDuel web đang chạy: http://localhost:%d   (dừng: Ctrl+C)" % PORT)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
