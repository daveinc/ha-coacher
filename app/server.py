"""HA Coacher: a small, dependency-free Home Assistant app service."""
from __future__ import annotations

import json
import mimetypes
import os
import threading
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"
SCHEMA = ROOT / "content" / "assessment-schema.json"
CONTEXT_FILES = (
    "COACHER_PERSONA.md",
    "COACHING_KNOWLEDGE_BASE.md",
    "BEHAVIOR_HOOKS.md",
    "RESEARCH_LOG.md",
    "RUNTIME_LOAD_ORDER.md",
)
DATA = Path(os.environ.get("COACH_DATA_DIR", "/data"))
STATE_FILE = DATA / "state.json"
OPTIONS_FILE = DATA / "options.json"
PORT = int(os.environ.get("COACH_PORT", "8099"))
LOCK = threading.Lock()


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def defaults() -> dict:
    return {
        "profile": {"country": "Israel", "currency": "ILS", "income": "12500", "target": "Financial stability, motivation, and reduced overwhelm"},
        "assessment": {"answers": {}, "scores": {}, "updated_at": None},
        "checkins": [], "commitments": [], "sessions": [], "messages": [], "reminders": [],
    }


def load_options() -> dict:
    try:
        return json.loads(OPTIONS_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"notification_service": "", "conversation_agent_id": "", "reminder_enabled": True, "timezone": "Asia/Jerusalem"}


def save_state(state: dict) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    temp = STATE_FILE.with_suffix(".tmp")
    temp.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(temp, STATE_FILE)


def load_state() -> dict:
    base = defaults()
    try:
        stored = json.loads(STATE_FILE.read_text(encoding="utf-8"))
        base.update(stored)
        base["profile"].update(stored.get("profile", {}))
        return base
    except (OSError, json.JSONDecodeError):
        save_state(base)
        return base


def coach_context() -> dict:
    """Expose versioned coaching instructions to a local runtime or HA agent."""
    content = {}
    for name in CONTEXT_FILES:
        file = ROOT / "content" / name
        try:
            content[name] = file.read_text(encoding="utf-8")
        except OSError:
            content[name] = ""
    return {"version": "0.1.2", "load_order": list(CONTEXT_FILES), "content": content}


def score(answers: dict) -> dict:
    who = [answers.get(f"who5_{i}") for i in range(1, 6)]
    who_raw = sum(int(v) for v in who) if all(v not in (None, "") for v in who) else None
    cfpb = [answers.get(f"cfpb_{i}") for i in range(1, 11)]
    cfpb_raw = None
    if all(v not in (None, "") for v in cfpb):
        positive = {1, 2, 4, 8}
        cfpb_raw = sum((4 - int(v)) if i in positive else int(v) for i, v in enumerate(cfpb, 1))
    return {"who5_raw_0_25": who_raw, "who5_0_100": who_raw * 4 if who_raw is not None else None, "cfpb_raw": cfpb_raw}


def json_request(url: str, payload: dict) -> dict:
    token = os.environ.get("SUPERVISOR_TOKEN", "")
    if not token:
        raise RuntimeError("SUPERVISOR_TOKEN is unavailable")
    request = urllib.request.Request(url, data=json.dumps(payload).encode(), method="POST", headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=10) as response:
        raw = response.read().decode("utf-8")
        return json.loads(raw) if raw else {}


def notify(message: str) -> tuple[bool, str]:
    service = str(load_options().get("notification_service", "")).strip()
    if not service or "." not in service:
        return False, "notification_service is not configured"
    domain, name = service.split(".", 1)
    try:
        json_request(f"http://supervisor/core/api/services/{domain}/{name}", {"title": "HA Coacher", "message": message})
        return True, service
    except (RuntimeError, urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        return False, str(exc)


def conversation(text: str) -> str:
    options = load_options()
    agent = str(options.get("conversation_agent_id", "")).strip()
    if not agent:
        return "I’ve recorded that. What would make the next step smaller, clearer, or more likely to happen?"
    try:
        result = json_request("http://supervisor/core/api/conversation/process", {"text": text, "language": "en", "agent_id": agent})
        speech = result.get("response", {}).get("speech", {}).get("plain", {}).get("speech")
        return speech or "Home Assistant returned no spoken response."
    except (RuntimeError, urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        return f"The conversation bridge is unavailable right now: {exc}"


def reminder_worker() -> None:
    while True:
        try:
            if load_options().get("reminder_enabled", True):
                with LOCK:
                    state = load_state()
                    changed = False
                    for item in state["reminders"]:
                        if not item.get("enabled", True) or item.get("sent_at"):
                            continue
                        due = datetime.fromisoformat(item["due_at"].replace("Z", "+00:00"))
                        if due <= datetime.now(timezone.utc):
                            ok, detail = notify(item["message"])
                            item.update({"sent_at": now(), "delivery": "sent" if ok else "failed", "detail": detail})
                            changed = True
                    if changed:
                        save_state(state)
        except Exception as exc:
            print(f"[reminders] {exc}", flush=True)
        threading.Event().wait(15)


class Handler(BaseHTTPRequestHandler):
    server_version = "HA-Coacher/0.1"

    def log_message(self, fmt, *args):
        print(f"[{datetime.now().isoformat(timespec='seconds')}] {fmt % args}", flush=True)

    def allowed(self) -> bool:
        return self.client_address[0] in {"127.0.0.1", "::1", "172.30.32.2"}

    def send_json(self, value: dict, status: int = 200):
        raw = json.dumps(value, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if length > 100_000:
            raise ValueError("request too large")
        return json.loads(self.rfile.read(length) or b"{}")

    def do_GET(self):
        if not self.allowed():
            self.send_json({"error": "forbidden"}, 403)
            return
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            self.send_json({"ok": True, "service": "ha-coacher"})
            return
        if parsed.path == "/api/status":
            with LOCK:
                self.send_json({"ok": True, "state": load_state(), "options": {k: v for k, v in load_options().items() if k != "token"}})
            return
        if parsed.path == "/api/assessment/schema":
            self.send_json(json.loads(SCHEMA.read_text(encoding="utf-8")))
            return
        if parsed.path == "/api/coach-context":
            self.send_json(coach_context())
            return
        if parsed.path.startswith("/api/"):
            self.send_json({"error": "not found"}, 404)
            return
        relative = "index.html" if parsed.path in ("", "/") else parsed.path.lstrip("/")
        file = (WEB / relative).resolve()
        if not file.is_file() or WEB.resolve() not in file.parents:
            self.send_json({"error": "not found"}, 404)
            return
        raw = file.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", mimetypes.guess_type(file.name)[0] or "application/octet-stream")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_POST(self):
        if not self.allowed():
            self.send_json({"error": "forbidden"}, 403)
            return
        parsed = urlparse(self.path)
        try:
            data = self.read_json()
        except Exception as exc:
            self.send_json({"error": str(exc)}, 400)
            return
        with LOCK:
            state = load_state()
            try:
                if parsed.path == "/api/assessment":
                    answers = data.get("answers", {})
                    state["assessment"] = {"answers": answers, "scores": score(answers), "updated_at": now()}
                elif parsed.path == "/api/checkins":
                    state["checkins"].insert(0, {"id": str(uuid.uuid4()), "created_at": now(), "energy": data.get("energy"), "control": data.get("control"), "note": str(data.get("note", "")).strip()})
                elif parsed.path == "/api/commitments":
                    text = str(data.get("text", "")).strip()
                    if not text:
                        raise ValueError("commitment text is required")
                    state["commitments"].insert(0, {"id": str(uuid.uuid4()), "created_at": now(), "due": str(data.get("due", "")), "text": text, "confidence": data.get("confidence"), "status": "active"})
                elif parsed.path.startswith("/api/commitments/") and parsed.path.endswith("/complete"):
                    item = next((x for x in state["commitments"] if x["id"] == parsed.path.split("/")[3]), None)
                    if not item:
                        raise ValueError("commitment not found")
                    item.update({"status": "complete", "completed_at": now(), "evidence": str(data.get("evidence", ""))})
                elif parsed.path == "/api/sessions":
                    state["sessions"].insert(0, {"id": str(uuid.uuid4()), "created_at": now(), "focus": str(data.get("focus", "")), "summary": str(data.get("summary", "")), "next_step": str(data.get("next_step", ""))})
                elif parsed.path == "/api/reminders":
                    due = str(data.get("due_at", "")).strip()
                    datetime.fromisoformat(due.replace("Z", "+00:00"))
                    message = str(data.get("message", "")).strip()
                    if not message:
                        raise ValueError("message is required")
                    state["reminders"].insert(0, {"id": str(uuid.uuid4()), "created_at": now(), "message": message, "due_at": due, "enabled": True, "sent_at": None})
                elif parsed.path == "/api/reminders/test":
                    ok, detail = notify(str(data.get("message", "Coach check-in: what matters most today?")))
                    if not ok:
                        raise ValueError(detail)
                elif parsed.path == "/api/talk":
                    text = str(data.get("text", "")).strip()
                    if not text:
                        raise ValueError("text is required")
                    reply = conversation(text)
                    state["messages"].append({"id": str(uuid.uuid4()), "created_at": now(), "user": text, "assistant": reply})
                    save_state(state)
                    self.send_json({"ok": True, "reply": reply, "state": state})
                    return
                else:
                    self.send_json({"error": "not found"}, 404)
                    return
            except (ValueError, TypeError) as exc:
                self.send_json({"error": str(exc)}, 400)
                return
            save_state(state)
        self.send_json({"ok": True, "state": state})


if __name__ == "__main__":
    DATA.mkdir(parents=True, exist_ok=True)
    threading.Thread(target=reminder_worker, daemon=True, name="coach-reminders").start()
    print(f"HA Coacher listening on port {PORT}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
