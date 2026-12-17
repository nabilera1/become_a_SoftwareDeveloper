def join(names, student, limit):
    if student in names:
        return "이미 신청", names
    if len(names) >= limit:
        return "마감", names
    return "접수", names + [student]

names = ["A"]
for student in ["B", "A", "C"]:
    status, names = join(names, student, 2)
    print(status, names)
