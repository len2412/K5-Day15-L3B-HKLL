"""Nối model — chỗ DUY NHẤT trong bản chạy thử gọi model AI. NHÓM VIẾT phần gọi model thật.

Hợp đồng (giữ nguyên để khung đo được token):
    call_model(system: str, user: str) -> dict với 4 khoá
        "text":       str   chữ model trả về
        "model":      str   tên model đã gọi (để tra giá ở bảng giá model)
        "tokens_in":  int   số token vào, lấy từ trường usage trong phản hồi API — KHÔNG ước lượng
        "tokens_out": int   số token ra, gồm cả token suy luận / suy nghĩ nếu API tính riêng
    @model_call (từ tracing.py) tự ghi mỗi lần gọi vào trace; agent.py gọi call_model bao nhiêu lần
    cũng được, khung tự cộng token.
    Lỗi gọi model (hết lượt, sai key, mất mạng): cứ để exception bay ra — khung ghi lỗi vào cột error.

Chế độ giả (mặc định khi .env chưa có MODEL_PROVIDER, hoặc MODEL_PROVIDER=fake):
    trả một câu giả cố định, model "fake", token 0 — để luồng chạy hết từ trước CP2 (guide bước 3.2).
    Lượt `run.py eval` / `run.py simulate` chạy bằng model giả KHÔNG được tính.

Nối model thật: điền .env (chép từ .env.example), rồi viết nhánh gọi API ở dưới theo docs/connect-model.md
(có ví dụ OpenAI, Claude, model chạy trên máy, và cách nối nhà cung cấp khác). Không dán API key vào file này.
"""
import os

from tracing import model_call

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_env(path=os.path.join(ROOT, ".env")):
    """Đọc file .env (KEY=VALUE mỗi dòng) vào biến môi trường, không ghi đè biến đã có. Khung — không cần sửa."""
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env()
MODEL_PROVIDER = (os.environ.get("MODEL_PROVIDER") or "fake").strip().lower()
MODEL_NAME = (os.environ.get("MODEL_NAME") or "").strip()
API_KEY = (os.environ.get("API_KEY") or "").strip()


@model_call
def call_model(system: str, user: str) -> dict:
    if MODEL_PROVIDER == "fake":
        return {"text": "[MathDuel CP2: model giả]", "model": "fake", "tokens_in": 0, "tokens_out": 0}

    if MODEL_PROVIDER == "openrouter":
        r = call_openrouter(system, user)
        return {"text": r["text"], "model": MODEL_NAME, "tokens_in": int(r["tokens_in"]), "tokens_out": int(r["tokens_out"])}
    raise NotImplementedError(
        "chưa viết phần gọi model thật cho MODEL_PROVIDER=%s trong codebase/ai.py — xem docs/connect-model.md"
        % MODEL_PROVIDER)


URL_OPENROUTER = "https://openrouter.ai/api/v1/chat/completions"


def post_json(url, headers, body, timeout=90):
    """Gửi POST JSON, trả JSON phản hồi (thư viện chuẩn urllib). Không in key."""
    import json
    import urllib.error
    import urllib.request
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"), method="POST",
                                 headers=dict({"Content-Type": "application/json"}, **headers))
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise RuntimeError("HTTP %d: %s" % (e.code, e.read().decode("utf-8", "replace")[:300]))


@model_call
def call_model_parts(system: str, parts: list) -> dict:
    """Gọi model với nội dung nhiều phần (chữ + ảnh + file PDF) — dùng cho bước tách đề ở web.
    parts: danh sách content part theo định dạng OpenAI/OpenRouter
      {"type": "text", "text": ...} · {"type": "image_url", "image_url": {"url": "data:image/png;base64,..."}}
      {"type": "file", "file": {"filename": "de.pdf", "file_data": "data:application/pdf;base64,..."}}
    Trả đúng 4 khoá như call_model."""
    if MODEL_PROVIDER == "fake":
        return {"text": "[MathDuel: model giả — không tách được đề]", "model": "fake", "tokens_in": 0, "tokens_out": 0}
    if MODEL_PROVIDER != "openrouter":
        raise NotImplementedError("tách đề PDF/DOCX hiện chỉ nối OpenRouter (MODEL_PROVIDER=openrouter)")
    r = call_openrouter(system, parts, timeout=300)
    return {"text": r["text"], "model": MODEL_NAME, "tokens_in": int(r["tokens_in"]), "tokens_out": int(r["tokens_out"])}


def call_openrouter(system, user, timeout=150):
    """OpenRouter (API định dạng OpenAI). user: chuỗi hoặc danh sách content part.
    Token lấy từ trường usage của phản hồi, không ước lượng."""
    if not API_KEY:
        raise RuntimeError("thiếu API_KEY trong .env")
    messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": user}]
    body = {"model": MODEL_NAME, "messages": messages, "temperature": 0}
    if isinstance(user, list) and any(p.get("type") == "file" for p in user):
        body["plugins"] = [{"id": "file-parser", "pdf": {"engine": "native"}}]  # model tự đọc PDF (cả hình)
    import time
    for attempt in range(3):  # lỗi mạng tạm thời (timeout, mất kết nối): thử lại tối đa 3 lần
        try:
            data = post_json(URL_OPENROUTER, {"Authorization": "Bearer " + API_KEY}, body, timeout=timeout)
            break
        except (OSError, ConnectionError) as e:
            if attempt == 2:
                raise
            time.sleep(3 * (attempt + 1))
    u = data["usage"]
    return {"text": data["choices"][0]["message"]["content"] or "",
            "tokens_in": u["prompt_tokens"], "tokens_out": u["completion_tokens"]}
