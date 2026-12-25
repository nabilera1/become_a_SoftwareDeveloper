"""급식 서비스 완성하기 - 화면, 서버, 데이터베이스 연결              [풀스택]

06단원의 급식 조회를 진짜 웹 서비스로 만들었습니다. 설치할 패키지는 없습니다.

  실행   python meal_server.py
  접속   브라우저에서 http://localhost:8000
  종료   터미널에서 Ctrl + C

내 컴퓨터에서만 접속되는 연습용 서버입니다. 인터넷에 공개하는 용도로 쓰지 마세요.
"""
import json
import sqlite3
from datetime import date
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

# ---------- 1. 데이터베이스 ----------
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE meals(day TEXT PRIMARY KEY, menu TEXT)")
db.executemany("INSERT INTO meals VALUES (?, ?)", [
    ("2026-12-21", "잡곡밥, 된장국, 불고기"),
    ("2026-12-22", "카레라이스, 달걀국, 김치"),
    ("2026-12-23", "비빔밥, 콩나물국, 귤")])


def find_meal(day):
    """(상태 번호, 보낼 자료)를 돌려준다. 화면이나 통신과 상관없이 따로 시험할 수 있다"""
    try:
        if date.fromisoformat(day).isoformat() != day:
            raise ValueError
    except ValueError:
        return 400, {"error": "날짜 형식이 올바르지 않습니다. 예: 2026-12-21"}
    row = db.execute("SELECT menu FROM meals WHERE day = ?", (day,)).fetchone()
    if row is None:
        return 404, {"error": "등록된 급식이 없습니다."}
    return 200, {"day": day, "menu": row[0].split(", ")}


# ---------- 2. 화면 (HTML + JavaScript) ----------
PAGE = """<!doctype html>
<html lang="ko"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>오늘의 급식</title>
<style>
  body { font: 18px/1.7 sans-serif; max-width: 480px; margin: 40px auto; padding: 0 20px }
  button, input { font: inherit; padding: 8px 12px }
  .error { color: #b3261e }
</style>
<h1>오늘의 급식</h1>
<label>날짜 <input id="day" type="date" value="2026-12-21"></label>
<button id="go">조회</button>
<div id="result" aria-live="polite"></div>
<script>
const result = document.querySelector("#result");
document.querySelector("#go").onclick = async () => {
  const day = document.querySelector("#day").value;
  try {
    const answer = await fetch("/meals?date=" + encodeURIComponent(day));
    const data = await answer.json();
    // textContent를 쓰면 메뉴에 이상한 태그가 들어 있어도 글자로만 보인다
    result.textContent = answer.ok ? data.menu.join(" / ") : data.error;
    result.className = answer.ok ? "" : "error";
  } catch {
    result.textContent = "서버에 연결할 수 없습니다. 서버가 켜져 있는지 확인하세요.";
    result.className = "error";
  }
};
</script></html>"""


# ---------- 3. 서버: 주소를 보고 알맞은 답을 보낸다 ----------
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/":
            self.reply(200, "text/html", PAGE)
        elif url.path == "/meals":
            day = parse_qs(url.query).get("date", [""])[0]
            status, data = find_meal(day)
            self.reply(status, "application/json", json.dumps(data, ensure_ascii=False))
        else:
            self.reply(404, "text/plain", "없는 주소입니다.")

    def reply(self, status, kind, text):
        body = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), Handler)      # 127.0.0.1 = 내 컴퓨터에서만
    print("http://localhost:8000 을 브라우저에서 여세요. 끝내려면 Ctrl + C")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("서버를 종료합니다.")
        server.server_close()
        db.close()
