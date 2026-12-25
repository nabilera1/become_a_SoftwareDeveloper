"""도서 대출 데이터베이스 - 표를 나누고 다시 합치기          [데이터베이스 · 백엔드]

책 정보와 대출 기록을 두 표로 나눠 저장한 뒤 JOIN으로 합쳐 봅니다.
파이썬에 들어 있는 SQLite를 쓰므로 따로 설치할 것이 없습니다.
"""
import sqlite3

db = sqlite3.connect(":memory:")           # 메모리에만 만드는 연습용 데이터베이스
db.execute("PRAGMA foreign_keys = ON")     # 없는 책을 빌리는 기록을 막는다
db.executescript("""
CREATE TABLE books(
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    genre TEXT NOT NULL
);
CREATE TABLE loans(
    book_id INTEGER NOT NULL REFERENCES books(id),
    student TEXT NOT NULL,
    returned INTEGER NOT NULL DEFAULT 0    -- 0: 대출 중, 1: 반납
);
""")
db.executemany("INSERT INTO books VALUES (?, ?, ?)", [
    (1, "처음 만나는 파이썬", "컴퓨터"),
    (2, "우주를 읽는 시간", "과학"),
    (3, "알고리즘 산책", "컴퓨터"),
    (4, "바다의 지도", "과학")])
db.executemany("INSERT INTO loans VALUES (?, ?, ?)", [
    (1, "S01", 1), (1, "S02", 0), (3, "S01", 0), (2, "S03", 1), (1, "S04", 1)])


def show(question, sql, values=()):
    print("\n#", question)
    for row in db.execute(sql, values):
        print("  ", *row)


show("지금 대출 중인 책과 빌린 사람", """
    SELECT books.title, loans.student
    FROM loans JOIN books ON books.id = loans.book_id
    WHERE loans.returned = 0
    ORDER BY books.title""")

show("분야별 대출 횟수", """
    SELECT books.genre, COUNT(*)
    FROM loans JOIN books ON books.id = loans.book_id
    GROUP BY books.genre
    ORDER BY COUNT(*) DESC""")

show("한 번도 대출되지 않은 책", """
    SELECT title FROM books
    LEFT JOIN loans ON books.id = loans.book_id
    WHERE loans.book_id IS NULL""")

show("S01 학생이 빌린 책", """
    SELECT books.title, CASE returned WHEN 1 THEN '반납' ELSE '대출 중' END
    FROM loans JOIN books ON books.id = loans.book_id
    WHERE loans.student = ?""", ("S01",))

try:
    db.execute("INSERT INTO loans VALUES (99, 'S05', 0)")
except sqlite3.IntegrityError as error:
    print("\n없는 책(99번)을 빌리려 하자 데이터베이스가 거절:", error)
db.close()
