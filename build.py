"""교재와 사이트를 만드는 도구. 저장소 최상위 폴더에서 실행한다.

  python -m pip install Markdown
  python build.py            (Python 3.10 이상)

읽는 파일   source/*  examples/lab/*
만드는 파일 docs/*.html  examples/01.py~07.py  wikidocs/*.md  full.md
화면 모양은 docs/style.css, 동작은 docs/*.js 에서 직접 고친다.
"""
from html import escape
from pathlib import Path
import json
import re
import subprocess
import sys

import markdown

SITE = 'https://nabilera1.github.io/become_a_SoftwareDeveloper/docs/'
REPO = 'https://github.com/nabilera1/become_a_SoftwareDeveloper'
NAME = '개발자의 첫 프로젝트'
CONTACT_MD = ('김동균(nabilera1@naver.com)  \n웹사이트 : [teacher.wikidocs.net](https://teacher.wikidocs.net/)  \n'
              '블로그 : [blog.naver.com/nabilera1](https://blog.naver.com/nabilera1)')
CONTACT_HTML = ('김동균(nabilera1@naver.com)<br>웹사이트 : <a href="https://teacher.wikidocs.net/">teacher.wikidocs.net</a><br>'
                '블로그 : <a href="https://blog.naver.com/nabilera1">blog.naver.com/nabilera1</a>')


def read(path):
    return Path(path).read_text(encoding='utf8')


def save(path, text):
    Path(path).write_text(text, encoding='utf8', newline='\n')


def slug(text, sep):
    return re.sub(r'[^\w가-힣]+', sep, text.lower()).strip(sep)


def md(text):
    html = markdown.markdown(text, extensions=['tables', 'fenced_code', 'toc'],
                             extension_configs={'toc': {'slugify': slug}})
    return html.replace('<table>', '<div class="scroll"><table>').replace('</table>', '</table></div>')


# ---------- 공통 틀 ----------
MENU = [('index', '수업', 'index.html#course'), ('lab', '코드 실험실', 'lab.html'), ('jobs', '직무 사전', 'jobs.html'),
        ('finder', '적성 찾기', 'finder.html'), ('tools', '도구 시작하기', 'tools.html'),
        ('glossary', '용어 사전', 'glossary.html'), ('career', '포트폴리오', 'career.html')]


def render(name, title, body, menu=None, kind='page', scripts=(), desc=''):
    full = NAME if name == 'index' else f'{title} | {NAME}'
    desc = desc or '학교에서 만나는 문제를 코드로 풀며 소프트웨어 진로를 찾는 고등학생용 수업 자료'
    links = ''.join(f'<a href="{h}"{" class=on aria-current=page" if k == menu else ""}>{t}</a>' for k, t, h in MENU)
    tags = ''.join(f'<script src="{s}"></script>\n' for s in ('site.js', *scripts))
    save(f'docs/{name}.html', f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full}</title>
<meta name="description" content="{escape(desc)}">
<meta property="og:title" content="{full}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE}preview.jpg">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<script>(function(){{var t;try{{t=localStorage.getItem('dev-theme')}}catch(e){{}}document.documentElement.dataset.theme=t||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light')}})()</script>
<link rel="stylesheet" href="style.css">
</head>
<body class="{kind}">
<header class="top"><div class="wrap">
<a class="logo" href="index.html"><svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="7" fill="#FF8A3D"/><path d="M12 10L6 16L12 22M20 10L26 16L20 22" fill="none" stroke="#1B1A2E" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>{NAME}</a>
<button class="menu-btn" type="button" aria-expanded="false">메뉴</button>
<nav class="menu" aria-label="주 메뉴">{links}</nav>
<button class="theme-btn" type="button" aria-label="밝은 화면과 어두운 화면 바꾸기" title="밝은 화면/어두운 화면"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 4a8 8 0 0 1 0 16Z" fill="currentColor"/></svg></button>
</div></header>
<main>
{body}
</main>
<footer class="foot"><div class="wrap"><div>{CONTACT_HTML}</div><div class="foot-links"><a href="{REPO}">깃허브 저장소</a><a href="{REPO}/archive/refs/heads/main.zip">전체 자료 내려받기(zip)</a></div></div></footer>
{tags}</body>
</html>
''')


def cell(code, filename, href):
    """웹에서 바로 고치고 실행하는 코드 칸. 실행은 run.js 가 맡는다"""
    lang = 'html' if filename.endswith('.html') else 'python'
    rows = code.count('\n') + 1
    return f'''<div class="cell" data-lang="{lang}" data-file="{filename}">
<div class="cell-head"><b>{filename}</b><button class="btn small run" type="button">실행</button><button class="btn small ghost reset" type="button">처음 코드로</button><button class="btn small ghost copy" type="button">복사</button><a class="btn small ghost" href="{href}" download>내려받기</a></div>
<div class="ed"><pre aria-hidden="true"></pre><textarea rows="{rows}" spellcheck="false" autocapitalize="off" autocomplete="off" wrap="off" aria-label="{filename} 코드. 탭 키는 들여쓰기이며, Esc를 누른 뒤 탭을 누르면 다음 칸으로 갑니다.">
{escape(code)}</textarea></div>
<div class="out" aria-live="polite" hidden></div>
</div>'''


def static_code(code, lang='plaintext'):
    return f'<pre><code class="language-{lang}">{escape(code)}</code></pre>'


# ---------- 자료 읽기 ----------
book = json.loads(read('source/book.json'))
units = read('source/labs.txt').strip().split('\n@\n')
labs = json.loads(read('source/lab.json'))['lab']
jobs = json.loads(read('source/jobs.json'))
finder = json.loads(read('source/finder.json'))
terms = [line.split('|') for line in read('source/glossary.txt').splitlines() if line.strip()]
JOB = {j['id']: j['name'] for j in jobs}
assert len(book) == len(units) == 7
assert all(len(t) == 4 for t in terms), '용어 사전은 한 줄에 네 칸'
assert all(j in JOB for lab in labs for j in lab['jobs'])

# 예제를 실제로 실행해 '예상 결과'를 만든다. 오류가 나면 여기서 멈춘다.
for lab in labs:
    path = Path('examples/lab') / lab['file']
    lab['code'] = read(path).rstrip('\n')
    lab['out'] = ''
    if path.suffix == '.py' and not lab.get('local'):
        done = subprocess.run([sys.executable, '-X', 'utf8', '-I', str(path)], capture_output=True, encoding='utf8', timeout=60)
        assert done.returncode == 0, (lab['file'], done.stderr)
        lab['out'] = done.stdout.strip('\n')

LEVEL = {1: '기본', 2: '응용', 3: '심화'}


def lab_row(lab):
    names = ', '.join(JOB[j] for j in lab['jobs'])
    return (f'<li data-jobs="{" ".join(lab["jobs"])}"><a href="code-{lab["slug"]}.html"><b>{lab["title"]}</b></a>'
            f'<p>{lab["story"]}</p><small>{LEVEL[lab["level"]]} / {names} / {lab["concept"]}</small></li>')


# ---------- 01~07 단원 ----------
refs = ['https://git-scm.com/book/ko/v2', 'https://developer.android.com/courses/pathways/android-basics-compose-unit-1-pathway-1', 'https://survey.stackoverflow.co/2026/technology', 'https://developer.samsung.com/mobile/galaxy-sdk-getting-started.html', 'https://github.com/pricing', 'https://developer.mozilla.org/ko/docs/Web/HTTP/Reference/Status', 'https://kubernetes.io/ko/docs/concepts/overview/']
unit_rows, toc, allmd = '', '', []
for i, (b, unit) in enumerate(zip(book, units), 1):
    num, title = f'{i:02}', b['title']
    top, code, out, end = [x.strip() for x in unit.split('\n~\n')]
    meta, desc = top.split('\n')
    role, task, lang, ext = meta.split('|')
    trend, work, *questions = end.splitlines()
    topic, ex, url = trend.split('|')
    qs = b['quiz'] + questions
    assert [x.count('|') for x in qs] == [3] * 5 + [1] * 5, (num, qs)
    save(f'examples/{num}.{ext}', code + '\n')
    unit_rows += f'<li><span class="no">{i}</span><div><h3><a href="{num}.html">{title}</a></h3><p>{task}</p></div><small>{role}</small></li>\n'
    toc += f'* {num}　{title} — {role} ({num}.md)\n'
    intro = '\n\n'.join(b['body'])
    extra = ''
    if i == 5:
        extra = ' · [Docker](https://docs.docker.com/subscription-billing/desktop-license/) · [Apple](https://developer.apple.com/help/account/membership/program-enrollment) · [Google Play](https://support.google.com/googleplay/android-developer/answer/6112435)'
    how = {'py': f'Python 3.10 이상에서 아래 코드를 {num}.py로 저장하고 터미널에서 `python {num}.py`를 실행하세요. 추가 패키지는 필요 없습니다.', 'html': '메모장에 코드를 붙여 넣어 UTF-8 형식으로 02.html에 저장하고 브라우저에서 여세요.', 'txt': '직접 실행하지 않는 의사코드입니다. 종이에 요청 번호와 남은 자리 수를 적고 한 줄씩 따라가세요.'}[ext]
    head = f"""# {num}　{title}

**진로 탐구 · {role}**

{b['intro']}

{intro}

## IT 트렌드 · {topic}

{ex}

[트렌드 자료]({url}) · [더 읽기]({refs[i-1]}){extra}

## 실습 · {task}

{desc}

"""
    tail = f"""## 포트폴리오 과제

{work}

"""
    quiz_head = """## 확인 퀴즈

1~5번은 한 가지를 선택하세요. 6~10번은 먼저 자신의 말로 답을 적은 뒤 예시 답안과 비교하세요."""
    body = head + f"""**{lang}** — {how}

```{ext if ext != 'py' else 'python'}
{code}
```

### 예상 결과

```
{out}
```

""" + tail + quiz_head
    # 웹 화면: 코드 칸에서 바로 실행하고, 결과는 먼저 예상해 본 뒤 펼쳐 본다
    web = md(head)
    if ext == 'txt':
        web += f'<p>{how}</p>' + static_code(code)
    else:
        web += '<p>결과를 먼저 예상한 뒤 실행하세요. 코드는 마음껏 고쳐도 됩니다.</p>' + cell(code, f'{num}.{ext}', f'../examples/{num}.{ext}')
    web += f'<details><summary>예상 결과 보기</summary>{static_code(out)}</details>' + md(tail)
    related = ''.join(lab_row(x) for x in labs if x['after'] == num)
    if related:
        web += f'<h2>이어서 해 볼 코드</h2><ul class="labs">{related}</ul>'
    web += md(quiz_head)
    answers = quiz = ''
    for j, line in enumerate(qs, 1):
        q, *rest = line.split('|')
        options = ''
        quiz += f'\n\n**{j}. {q}**'
        if j <= 5:
            choices, k, why = rest
            opts = choices.split(' / ')
            assert len(opts) == 4
            for l, opt in enumerate(opts, 1):
                label = '①②③④'[l - 1] + ' ' + opt
                quiz += '\n\n' + label
                options += f'<label><input type="radio" name="q{j}" value="{l}"> {escape(label)}</label>'
            ans = '①②③④'[int(k) - 1] + ' ' + opts[int(k) - 1] + ' — ' + why
            options += f'<button class="btn small" type="button" data-key="{k}">채점</button> <span role="status"></span>'
        else:
            ans = rest[0]
            options = f'<textarea aria-label="{j}번 내 답" placeholder="내 답을 적어 보세요."></textarea>'
        answers += f'\n\n**{j}번**　{ans}'
        web += f'<article class="q" data-q="{j}"><h3>{j}. {escape(q)}</h3>{options}<details><summary>정답과 해설</summary><p>{escape(ans)}</p></details></article>'
    full = body + quiz + '\n\n## 정답과 해설' + answers + '\n'
    save(f'wikidocs/{num}.md', full)
    allmd.append(full)
    prev = f'<a href="{i-1:02}.html">이전 단원</a>' if i > 1 else '<a href="index.html#course">전체 목차</a>'
    nxt = f'{i+1:02}.html' if i < 7 else 'career.html'
    render(num, title, f'''<div class="wrap doc">{web}
<div class="turnin"><p id="score" aria-live="polite">객관식 5문제 중 0문제 채점</p><button class="btn" id="copy-answers" type="button">내 답 모두 복사하기</button><p>답은 저장되지 않습니다. 복사해서 문서나 과제 제출란에 붙여 넣으세요.</p></div>
<nav class="pager" aria-label="앞뒤 단원">{prev}<a href="{nxt}">다음 학습</a></nav></div>''', 'index', 'lesson', ('vendor/highlight.min.js', 'run.js', 'quiz.js'), b['intro'])

# ---------- 08 포트폴리오 ----------
career = read('source/career.md')
save('wikidocs/08.md', career)
render('career', '진로별 포트폴리오와 모의 면접', f'<div class="wrap doc">{md(career)}<p><a class="btn ghost" href="tools.html#7-readme-틀">README와 버그 보고서 틀 복사하러 가기</a></p></div>', 'career', scripts=('vendor/highlight.min.js', 'run.js'))

# ---------- 09 코드 실험실 ----------
used = [j for j in jobs if any(j['id'] in x['jobs'] for x in labs)]
chips = '<button type="button" data-job="" aria-pressed="true">전체</button>' + ''.join(f'<button type="button" data-job="{j["id"]}" aria-pressed="false">{j["name"]}</button>' for j in used)
render('lab', '코드 실험실', f'''<div class="wrap"><h1>코드 실험실</h1>
<p class="lead">직무마다 실제로 하는 일을 작은 프로그램으로 옮겼습니다. 웹에서 바로 실행하고, 한 줄씩 고치며 무엇이 달라지는지 확인하세요.</p>
<div class="chips" role="group" aria-label="직무로 고르기">{chips}</div>
<p id="lab-count" aria-live="polite">예제 {len(labs)}개</p>
<ul class="labs">{''.join(map(lab_row, sorted(labs, key=lambda x: x['level'])))}</ul></div>''', 'lab', scripts=('pages.js',), desc=f'직무별 예제 코드 {len(labs)}개를 웹에서 바로 실행하고 고쳐 보기')

lab_md = '# 09　코드 실험실\n\n직무마다 실제로 하는 일을 작은 프로그램으로 옮겼습니다. 결과를 먼저 예상하고 실행한 뒤, 미션을 골라 코드를 고쳐 보세요.\n'
for n, lab in enumerate(labs):
    q, a = lab['q']
    names = ', '.join(f'<a href="jobs.html#{j}">{JOB[j]}</a>' for j in lab['jobs'])
    href = f'../examples/lab/{lab["file"]}'
    missions = ''.join(f'<li><b>{t}</b> {escape(m)}</li>' for t, m in zip(('기본', '응용', '심화'), lab['mission']))
    if lab.get('local'):
        run = ('<p>서버를 켜는 코드라 웹에서는 실행할 수 없습니다. 파일을 내려받아 내 컴퓨터에서 실행하세요. 처음이라면 <a href="tools.html">도구 시작하기</a>를 먼저 보세요.</p>'
               f'<p><a class="btn" href="{href}" download>{lab["file"]} 내려받기</a></p>' + static_code(lab['code'], 'python'))
    else:
        run = '<p>결과를 먼저 예상한 뒤 실행하세요.</p>' + cell(lab['code'], lab['file'], href)
        if lab['out']:
            run += f'<details><summary>예상 결과 보기</summary>{static_code(lab["out"])}</details>'
    prev, nxt = labs[n - 1], labs[(n + 1) % len(labs)]
    render('code-' + lab['slug'], lab['title'], f'''<div class="wrap doc"><p class="crumb"><a href="lab.html">코드 실험실</a></p>
<h1>{lab['title']}</h1>
<p class="lead">{lab['story']}</p>
<dl class="facts"><div><dt>관련 직무</dt><dd>{names}</dd></div><div><dt>난이도</dt><dd>{LEVEL[lab['level']]}</dd></div><div><dt>배우는 것</dt><dd>{lab['concept']}</dd></div><div><dt>먼저 볼 단원</dt><dd><a href="{lab['after']}.html">{lab['after']} {book[int(lab['after'])-1]['title']}</a></dd></div></dl>
<h2>실행하기</h2>{run}
<h2>코드에서 눈여겨볼 곳</h2><ul>{''.join(f'<li>{escape(r)}</li>' for r in lab['read'])}</ul>
<h2>바꿔 보기</h2><ul class="mission">{missions}</ul>
<h2>생각해 보기</h2><article class="q"><h3>{escape(q)}</h3><details><summary>예시 답안</summary><p>{escape(a)}</p></details></article>
<nav class="pager" aria-label="다른 예제"><a href="code-{prev['slug']}.html">{prev['title']}</a><a href="code-{nxt['slug']}.html">{nxt['title']}</a></nav></div>''', 'lab', 'lesson', ('vendor/highlight.min.js', 'run.js'), lab['story'])
    ext = Path(lab['file']).suffix[1:]
    lab_md += f'''
## {lab['title']}

**{', '.join(JOB[j] for j in lab['jobs'])} · {LEVEL[lab['level']]}** — {lab['concept']}

{lab['story']}

[웹에서 바로 실행하기]({SITE}code-{lab['slug']}.html)

```{'python' if ext == 'py' else ext}
{lab['code']}
```
''' + (f"\n### 실행 결과 · {lab['title']}\n\n```\n{lab['out']}\n```\n" if lab['out'] else '') + '\n' + '\n'.join(f'- **{t}** {m}' for t, m in zip(('기본', '응용', '심화'), lab['mission'])) + f'\n\n**생각해 보기** {q}\n\n예시 답안: {a}\n'
save('wikidocs/09.md', lab_md)

# ---------- 10 직무 사전 ----------
job_html, job_md = '', '# 10　직무 사전\n\n같은 서비스를 만들어도 맡는 일은 저마다 다릅니다. 마음이 가는 직무를 두 개 골라 비교해 보세요. 회사와 팀에 따라 하는 일의 범위는 달라질 수 있습니다.\n'
for j in jobs:
    mine = [x for x in labs if j['id'] in x['jobs']]
    code_links = ''.join(f'<a class="btn small ghost" href="code-{x["slug"]}.html">{x["title"]}</a>' for x in mine)
    unit = f'{j["unit"]} {book[int(j["unit"])-1]["title"]}'
    job_html += f'''<section class="job" id="{j['id']}"><div><h2>{j['name']}</h2><p>{j['one']}</p><blockquote>{j['ask']}</blockquote></div>
<div><dl><dt>이런 하루</dt><dd>{j['day']}</dd><dt>잘 맞는 사람</dt><dd>{j['fit']} 잘 맞을 수 있습니다.</dd><dt>자주 쓰는 기술</dt><dd>{j['tech']}</dd><dt>이어지는 과목</dt><dd>{j['subject']}</dd></dl>
<div class="btns"><a class="btn small" href="{j['unit']}.html">{unit}</a>{code_links}</div></div></section>'''
    job_md += f"\n## {j['name']}\n\n{j['one']}\n\n- 이런 하루: {j['day']}\n- 잘 맞는 사람: {j['fit']} 잘 맞을 수 있습니다.\n- 자주 쓰는 기술: {j['tech']}\n- 이어지는 과목: {j['subject']}\n- 늘 묻는 질문: {j['ask']}\n- 관련 단원: {unit}\n"
job_nav = ''.join(f'<a href="#{j["id"]}">{j["name"]}</a>' for j in jobs)
render('jobs', '직무 사전', f'''<div class="wrap"><h1>직무 사전</h1>
<p class="lead">같은 서비스를 만들어도 맡는 일은 저마다 다릅니다. 마음이 가는 직무를 두 개 골라 비교해 보세요. 회사와 팀에 따라 하는 일의 범위는 달라질 수 있습니다.</p>
<nav class="chips" aria-label="직무 바로 가기">{job_nav}</nav>{job_html}
<p class="note">학과, 자격, 임금 같은 최신 정보는 <a href="https://www.career.go.kr/">커리어넷</a>에서 확인하세요.</p></div>''', 'jobs', desc='소프트웨어 직무 12가지의 하루, 쓰는 기술, 이어지는 과목과 연습 코드')
save('wikidocs/10.md', job_md)

# ---------- 적성 찾기 (웹 전용) ----------
save('docs/finder-data.js', '/* build.py 가 source/finder.json 과 source/jobs.json 으로 만든 파일 */\nconst FINDER = ' + json.dumps(finder, ensure_ascii=False) + ';\nconst JOBS = ' + json.dumps([dict(id=j['id'], name=j['name'], one=j['one'], unit=j['unit'], labs=[[x['slug'], x['title']] for x in labs if j['id'] in x['jobs']]) for j in jobs], ensure_ascii=False) + ';\n')
render('finder', '적성 찾기', f'''<div class="wrap doc"><h1>어떤 일부터 해 볼까요?</h1>
<p class="lead">질문 {len(finder)}개에 가까운 답을 고르면 먼저 체험해 볼 직무 세 가지를 추천합니다.</p>
<p class="note">수업용으로 만든 탐색 활동이며 표준화된 심리 검사가 아닙니다. 결과는 저장하거나 전송하지 않습니다. 공식 진로 검사는 <a href="https://www.career.go.kr/">커리어넷</a>을 이용하세요.</p>
<form id="finder"><noscript>이 활동에는 자바스크립트가 필요합니다.</noscript></form><section id="finder-result" aria-live="polite" tabindex="-1"></section></div>''', 'finder', scripts=('finder-data.js', 'pages.js'), desc='질문 7개로 먼저 체험해 볼 소프트웨어 직무 찾기')

# ---------- 11 도구 ----------
tools = read('source/tools.md')
save('wikidocs/11.md', tools.replace('# 개발 도구 시작하기', '# 11　개발 도구 시작하기', 1))
links = ''.join(f'<a href="#{slug(t, "-")}">{t}</a>' for t in re.findall(r'^## (\d+\. .+)$', tools, re.M))
page = md(tools).replace('</h1>', f'</h1><nav class="jump" aria-label="이 쪽의 내용">{links}</nav>', 1)
render('tools', '개발 도구 시작하기', f'<div class="wrap doc copyable">{page}</div>', 'tools', scripts=('vendor/highlight.min.js', 'run.js'), desc='설치, 터미널, Git, 오류 메시지 읽기, README와 버그 보고서 틀')

# ---------- 12 용어 사전 ----------
groups = list(dict.fromkeys(t[2] for t in terms))
term_html = ''.join(f'<div data-group="{g}"><dt>{escape(w)}</dt><dd>{escape(d)}<small>{escape(e)}</small></dd></div>' for w, d, g, e in terms)
chips = '<button type="button" data-group="" aria-pressed="true">전체</button>' + ''.join(f'<button type="button" data-group="{g}" aria-pressed="false">{g}</button>' for g in groups)
render('glossary', '용어 사전', f'''<div class="wrap"><h1>용어 사전</h1>
<p class="lead">수업에 나오는 말을 한 문장과 예시로 풀었습니다.</p>
<label class="search">용어 찾기 <input id="term" type="search" placeholder="예: API, 테스트, 되돌리기"></label>
<div class="chips" role="group" aria-label="분야로 고르기">{chips}</div><p id="term-count" aria-live="polite">용어 {len(terms)}개</p>
<dl class="terms">{term_html}</dl></div>''', 'glossary', scripts=('pages.js',), desc=f'소프트웨어 개발 용어 {len(terms)}개를 쉬운 말과 예시로')
save('wikidocs/12.md', '# 12　용어 사전\n' + ''.join(f'\n## {g}\n\n| 용어 | 뜻 | 예시 |\n| --- | --- | --- |\n' + ''.join(f'| {w} | {d} | {e} |\n' for w, d, gg, e in terms if gg == g) for g in groups))

# ---------- 목차와 첫 화면 ----------
start = """# 개발자의 첫 프로젝트

어떤 일을 하는 개발자가 되고 싶나요? 궁금한 직무부터 읽어도 좋습니다. 각 장에서 결과를 먼저 예상하고 코드를 따라 실행한 다음, 조건을 하나 바꿔 보세요.

## 수업 방법

한 단원 50분을 기준으로 개념과 사례 10분, 실습 15분, 퀴즈 15분, 진로 발표 10분을 권합니다. 객관식은 각 1점, 서술형은 근거를 포함하면 1점으로 평가합니다. 예시와 달라도 근거가 타당하면 인정합니다.

"""
more = '* 08　진로별 포트폴리오와 모의 면접 (08.md)\n* 09　코드 실험실 (09.md)\n* 10　직무 사전 (10.md)\n* 11　개발 도구 시작하기 (11.md)\n* 12　용어 사전 (12.md)\n'
save('wikidocs/00.md', start + toc + more + '\n## 저자 연락처\n\n' + CONTACT_MD + '\n')
save('full.md', start + toc + '\n\n' + '\n\n'.join(allmd + [career] + [read(f'wikidocs/{n}.md') for n in ('09', '10', '11', '12')]) + '\n## 저자 연락처\n\n' + CONTACT_MD + '\n')

# 앱의 부분 -> 그 부분을 맡는 직무 (첫 화면 그림)
first_lab = {j['id']: next(x for x in labs if j['id'] in x['jobs']) for j in jobs}
panel = {j['id']: dict(name=j['name'], one=j['one'], ask=j['ask'], lab=first_lab[j['id']]['slug'], title=first_lab[j['id']]['title']) for j in jobs}
panel = json.dumps(panel, ensure_ascii=False).replace('<', '\\u003c')
b0 = next(j for j in jobs if j['id'] == 'backend')
render('index', NAME, f'''<section class="hero"><div class="wrap">
<div class="hero-copy"><h1>이 앱, 누가<br>만들었을까요?</h1>
<p>축제 예약 앱 하나에도 열두 가지 일이 들어 있습니다. 그림의 아무 곳이나 눌러 그 부분을 맡은 사람을 만나고, 그 사람이 쓰는 코드를 직접 실행해 보세요.</p>
<div class="btns"><a class="btn dark" href="01.html">첫 수업 시작하기</a><a class="btn line" href="finder.html">나에게 맞는 일 찾기</a></div></div>
<div class="stage">
<div class="phone" role="group" aria-label="축제 예약 앱. 누르면 담당 직무가 나옵니다.">
<div class="bar"><button data-j="mobile">알림 켜짐</button><button data-j="security">로그인 잠금</button></div>
<strong>우리 학교 축제</strong>
<button data-j="frontend" class="find">공연 이름 검색</button>
<div class="show"><span>밴드 공연<small>남은 자리 1</small></span><button data-j="backend" aria-pressed="true">예약</button></div>
<button data-j="ai" class="rec">이런 공연은 어때요? <b>과학 체험</b></button>
<div class="two"><button data-j="data" class="chart"><i style="height:35%"></i><i style="height:60%"></i><i style="height:100%"></i><i style="height:70%"></i><span>붐비는 시간</span></button>
<button data-j="game" class="star"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l3 6.500 7 .900-5.200 4.900 1.400 7L12 17.800 5.800 21.300l1.400-7L2 9.400l7-.900Z"/></svg><span>별 받기</span></button></div>
</div>
<div class="back" role="group" aria-label="앱 뒤에서 움직이는 것들">
<button data-j="embedded"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 14V5a2 2 0 0 1 4 0v9a4 4 0 1 1-4 0Z"/></svg>입구 온도 센서</button>
<button data-j="fullstack"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8h16l-4-4M21 16H5l4 4"/></svg>화면과 서버 잇기</button>
<button data-j="cloud"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h16v7H4zM4 13h16v7H4zM7 7.500h2M7 16.500h2"/></svg>서버 운영</button>
<button data-j="database"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6c0-4 16-4 16 0v12c0 4-16 4-16 0ZM4 6c0 4 16 4 16 0M4 12c0 4 16 4 16 0"/></svg>예약 기록</button>
<button data-j="qa"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6l2 2 3-4M3 14l2 2 3-4M11 6h10M11 14h10M11 21h10"/></svg>출시 전 검사</button>
</div>
<div class="who" aria-live="polite"><h2>{b0['name']}</h2><p>{b0['one']}</p><p class="ask">{b0['ask']}</p><div class="btns"><a class="btn small" href="code-{first_lab['backend']['slug']}.html">코드 해 보기: {first_lab['backend']['title']}</a><a class="btn small ghost" href="jobs.html#backend">직무 자세히</a></div></div>
</div></div></section>
<script type="application/json" id="panel">{panel}</script>

<section class="wrap sec" id="course"><h2>7단원 수업</h2><p class="lead">단원마다 학교에서 만날 법한 문제 하나를 코드로 풉니다. 한 단원은 50분이며 개념, 실습, 퀴즈 10문제, 포트폴리오 과제로 이루어집니다.</p>
<ol class="units">{unit_rows}<li><span class="no">8</span><div><h3><a href="career.html">나의 첫 포트폴리오</a></h3><p>4주 팀 프로젝트와 모의 면접으로 마무리해요.</p></div><small>진로 설계</small></li></ol></section>

<section class="wrap sec"><h2>코드 실험실</h2><p class="lead">설치 없이 웹에서 실행하고 고칠 수 있는 예제입니다. 무엇부터 할지 모르겠다면 이 네 가지로 시작하세요.</p>
<ul class="labs">{''.join(lab_row(next(x for x in labs if x['slug'] == s)) for s in ('weather-report', 'caesar-break', 'todo', 'catch-star'))}</ul><p><a class="btn" href="lab.html">예제 {len(labs)}개 모두 보기</a></p></section>

<section class="wrap sec"><h2>막힐 때 펼쳐 보세요</h2><ul class="help">
<li><a href="tools.html#2-터미널에서-파일-실행하기">파일을 어떻게 실행하나요?</a><p>터미널 명령 여섯 가지면 충분합니다.</p></li>
<li><a href="tools.html#4-오류-메시지-읽는-법">빨간 오류가 나왔어요</a><p>자주 만나는 오류 열 가지와 먼저 확인할 것.</p></li>
<li><a href="tools.html#3-git으로-첫-기록-남기기">Git이 어려워요</a><p>세 명령만 되풀이하면 첫 기록이 남습니다.</p></li>
<li><a href="tools.html#6-ai에게-질문하는-법">AI에게 어떻게 물어볼까요?</a><p>답이 아니라 힌트를 받는 질문 틀.</p></li>
<li><a href="glossary.html">이 말이 무슨 뜻이죠?</a><p>용어 {len(terms)}개를 쉬운 말과 예시로 풀었습니다.</p></li>
<li><a href="tools.html#7-readme-틀">README에 뭘 써야 하나요?</a><p>복사해서 빈칸만 채우는 틀.</p></li></ul></section>''', kind='home', scripts=('pages.js',))
print(f'단원 7개, 예제 {len(labs)}개, 직무 {len(jobs)}개, 용어 {len(terms)}개로 만들었습니다.')
