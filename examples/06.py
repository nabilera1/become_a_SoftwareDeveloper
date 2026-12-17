import sqlite3
from datetime import date

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE meals(day TEXT PRIMARY KEY, menu TEXT)")
db.execute("INSERT INTO meals VALUES (?, ?)",
           ("2026-12-18", "잡곡밥, 미역국, 두부조림"))

def meals(day):
    try:
        if date.fromisoformat(day).isoformat() != day:
            return 400, "날짜 형식 오류"
    except ValueError:
        return 400, "날짜 형식 오류"
    row = db.execute("SELECT menu FROM meals WHERE day = ?",
                     (day,)).fetchone()
    return (200, row[0]) if row else (404, "자료 없음")

for day in ["2026-12-18", "2026-12-19", "2026-02-30"]:
    print(*meals(day))
db.close()
