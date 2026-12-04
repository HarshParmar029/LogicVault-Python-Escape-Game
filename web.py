# ICT 3SEM PWP | HARSH PARMAR | 92500133012
"""web.py - LogicVault web edition (runs on localhost, no extra libraries).

Run:  python web.py     then open  http://localhost:8000
Re-uses the same rooms.py, player.py and leaderboard.py as the console game.
"""
import json
import threading
import time
import uuid
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import rooms
from leaderboard import TOP_N, load_scores, save_score
from player import Player

BASE = Path(__file__).parent
PORT = 8000
SESSIONS = {}
LOCK = threading.Lock()

ROOM_TITLES = ["Prime Door", "Fibonacci Lock", "Triangle Gate", "Secret File"]


def make_puzzle(idx):
    """Return (public puzzle dict for the browser, correct answer)."""
    if idx == 0:
        start, answer = rooms.generate_room1()
        return {"room": 1, "title": ROOM_TITLES[0], "kind": "number",
                "text": f"Enter the next prime number after {start}."}, answer
    if idx == 1:
        shown, answer = rooms.generate_room2()
        return {"room": 2, "title": ROOM_TITLES[1], "kind": "number",
                "text": "What number comes next?", "sequence": shown}, answer
    if idx == 2:
        options, letter = rooms.generate_room3()
        return {"room": 3, "title": ROOM_TITLES[2], "kind": "choice",
                "text": "Which is a right-angled triangle?",
                "options": [str(o) for o in options]}, letter
    line, answer = rooms.generate_room4()
    return {"room": 4, "title": ROOM_TITLES[3], "kind": "word",
            "text": "Which word appears exactly three times?", "clue": line}, answer


def check(idx, raw, answer):
    """Return 'correct', 'wrong' or 'invalid' (same rules as console game)."""
    raw = raw.strip()
    if idx in (0, 1):
        try:
            return "correct" if int(raw) == answer else "wrong"
        except ValueError:
            return "invalid"
    if idx == 2:
        r = raw.upper()
        if r not in ("A", "B", "C"):
            return "invalid"
        return "correct" if r == answer else "wrong"
    if not raw.isalpha():
        return "invalid"
    return "correct" if raw.lower() == answer else "wrong"


def leaderboard_rows():
    scores = sorted(load_scores(), key=lambda s: s[1])[:TOP_N]
    return [{"rank": i, "name": n, "time": t, "date": d}
            for i, (n, t, d) in enumerate(scores, 1)]


def api_start(data):
    name = str(data.get("name", "")).strip()[:20]
    if not name:
        return 400, {"error": "Name cannot be empty."}
    player = Player(name)
    player.start_timer()
    puzzle, answer = make_puzzle(0)
    sid = uuid.uuid4().hex
    with LOCK:
        SESSIONS[sid] = {"player": player, "idx": 0, "answer": answer}
    return 200, {"sid": sid, "name": name, "puzzle": puzzle, "elapsed": 0,
                 "penalties": 0}


def api_answer(data):
    with LOCK:
        s = SESSIONS.get(data.get("sid"))
        if not s:
            return 404, {"error": "Game not found. Start again."}
        player, idx = s["player"], s["idx"]
        result = check(idx, str(data.get("answer", "")), s["answer"])
        elapsed = time.time() - player._start
        if result != "correct":
            player.add_penalty()
            return 200, {"status": result, "penalties": player.penalties,
                         "penalty_seconds": player.penalty_seconds,
                         "elapsed": elapsed}
        s["idx"] += 1
        if s["idx"] < 4:
            puzzle, s["answer"] = make_puzzle(s["idx"])
            return 200, {"status": "correct", "puzzle": puzzle,
                         "penalties": player.penalties,
                         "penalty_seconds": player.penalty_seconds,
                         "elapsed": elapsed}
        player.finish()
        del SESSIONS[data["sid"]]
    save_score(player)
    rank = sum(1 for _, t, _ in load_scores() if t < round(player.escape_time, 1)) + 1
    return 200, {"status": "escaped", "name": player.name,
                 "time_taken": round(player.time_taken),
                 "penalty_seconds": player.penalty_seconds,
                 "escape_time": round(player.escape_time), "rank": rank}


def api_quit(data):
    with LOCK:
        SESSIONS.pop(data.get("sid"), None)
    return 200, {"status": "quit"}


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        raw = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            try:
                html = (BASE / "static" / "index.html").read_bytes()
                self._send(200, html, "text/html")
            except FileNotFoundError:
                self._send(500, b"static/index.html is missing", "text/plain")
        elif self.path == "/api/leaderboard":
            self._send(200, {"rows": leaderboard_rows()})
        else:
            self._send(404, {"error": "Not found"})

    def do_POST(self):
        routes = {"/api/start": api_start, "/api/answer": api_answer,
                  "/api/quit": api_quit}
        fn = routes.get(self.path)
        if not fn:
            return self._send(404, {"error": "Not found"})
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
        except (ValueError, json.JSONDecodeError):
            return self._send(400, {"error": "Bad request"})
        code, payload = fn(data)
        self._send(code, payload)

    def log_message(self, fmt, *args):  # keep terminal clean
        pass


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    url = f"http://localhost:{PORT}"
    print("(ICT 3SEM PWP | HARSH PARMAR | 92500133012)")
    print(f"LogicVault is running at {url}   (Ctrl+C to stop)")
    threading.Timer(1, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
