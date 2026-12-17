from collections import Counter

posts = [["Python", "SQL"], ["Java", "SQL"],
         ["Python", "Python"], ["SQL", "Java"]]
counts = Counter()
for post in posts:
    counts.update(set(post))
for skill, count in sorted(counts.items()):
    print(skill, f"{count / len(posts):.0%}")
