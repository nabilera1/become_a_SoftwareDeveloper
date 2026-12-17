"""Python 3.10+ and pip install Markdown. Run at repository root."""
from pathlib import Path
from html import escape
import json,markdown
def save(path,text): Path(path).write_text(text,encoding='utf8')
def md(s):return markdown.markdown(s,extensions=['tables','fenced_code']).replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
book=json.loads(Path('source/book.json').read_text(encoding='utf8'))
labs=Path('source/labs.txt').read_text(encoding='utf8').strip().split('\n@\n')
assert len(book)==len(labs)==7
def render(name,title,body):
 save('docs/'+name+'.html',f'''<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · 개발자의 첫 프로젝트</title><link rel="stylesheet" href="style.css">
<body class="{'home' if name=='index' else 'lesson'}"><header><a class="logo" href="index.html"><i>&lt;/&gt;</i>개발자의 첫 프로젝트</a><a href="index.html#course">학습 목차</a><a href="career.html">진로 탐색</a><button onclick="print()">인쇄</button></header><main>{body}</main><footer>소프트웨어 진로 탐구　 /　 2026.12　 ·　 <a href="https://github.com/nabilera1/become_a_SoftwareDeveloper">GitHub 저장소</a></footer><script src="quiz.js"></script></html>''')
def card(i,role,title,task,target):
 paths=['M3 4h18v6H3zM3 14h18v6H3zM7 7h1M7 17h1','M3 4h18v16H3zM3 9h18M7 6.5h1M11 6.5h1M9 9v11','M4 20V10M12 20V4M20 20v-7M2 20h20','M6 5l6-3 7 3v7q0 5-7 10-6-4-6-10zM9 11l2 2 5-5','M3 6h17v14H3zM3 6l14-4v4M21 11h-6v5h6z','M2 3h20v13H2zM8 21h8M12 16v5M6 8l3 2-3 2M12 12h4','M12 2v4M5 6h14v14H5zM2 11v5M22 11v5M9 11v2M15 11v2M10 17h4','M3 7h18v14H3zM8 7V3h8v4M3 12h18M12 11v3']
 return f'<a class="card tone{i%4}" href="{target}.html"><div><svg aria-hidden="true" viewBox="0 0 24 24"><path d="{paths[i-1]}"/></svg><b>{role}</b><em>{i:02}</em></div><h3>{title}</h3><p>{task}</p><span>학습하기　→</span></a>'
cards='';toc='';allmd=[]
refs=['https://git-scm.com/book/ko/v2','https://developer.android.com/courses/pathways/android-basics-compose-unit-1-pathway-1','https://survey.stackoverflow.co/2026/technology','https://developer.samsung.com/mobile/galaxy-sdk-getting-started.html','https://github.com/pricing','https://developer.mozilla.org/ko/docs/Web/HTTP/Reference/Status','https://kubernetes.io/ko/docs/concepts/overview/']
for i,(b,lab) in enumerate(zip(book,labs),1):
 num=f'{i:02}';title=b['title']
 top,code,out,end=[x.strip() for x in lab.split('\n~\n')]
 meta,desc=top.split('\n');role,task,lang,ext=meta.split('|')
 trend,work,*questions=end.splitlines()
 topic,ex,url=trend.split('|')
 qs=b['quiz']+questions
 assert [x.count('|') for x in qs]==[3]*5+[1]*5,(num,qs)
 save(f'examples/{num}.{ext}',code+'\n')
 cards+=card(i,role,title,task,num)
 toc+=f'* {num}　{title} — {role} ({num}.md)\n'
 intro='\n\n'.join(b['body'])

 extra=''
 if i==5:extra=' · [Docker](https://docs.docker.com/subscription-billing/desktop-license/) · [Apple](https://developer.apple.com/help/account/membership/program-enrollment) · [Google Play](https://support.google.com/googleplay/android-developer/answer/6112435)'
 how={'py':f'Python 3.10 이상에서 아래 코드를 {num}.py로 저장하고 터미널에서 `python {num}.py`를 실행하세요. 추가 패키지는 필요 없습니다.','html':'메모장에 코드를 붙여 넣어 UTF-8 형식으로 02.html에 저장하고 브라우저에서 여세요.','txt':'직접 실행하지 않는 의사코드입니다. 종이에 요청 번호와 남은 자리 수를 적고 한 줄씩 따라가세요.'}[ext]
 body=f"""# {num}　{title}

**진로 탐구 · {role}**

{b['intro']}

{intro}

## IT 트렌드 · {topic}

{ex}

[트렌드 자료]({url}) · [더 읽기]({refs[i-1]}){extra}

## 실습 · {task}

{desc}

**{lang}** — {how}

```{ext if ext!='py' else 'python'}
{code}
```

### 예상 결과

```
{out}
```

## 포트폴리오 과제

{work}

## 확인 퀴즈

1~5번은 한 가지를 선택하세요. 6~10번은 먼저 자신의 말로 답을 적은 뒤 예시 답안과 비교하세요."""
 html=md(body);answers='';quiz=''
 for j,line in enumerate(qs,1):
  q,*rest=line.split('|');options=''
  quiz+=f'\n\n**{j}. {q}**'
  if j<=5:
   choices,k,why=rest;opts=choices.split(' / ');assert len(opts)==4
   for l,opt in enumerate(opts,1):
    label='①②③④'[l-1]+' '+opt
    quiz+='\n\n'+label
    options+=f'<label><input type="radio" name="q{j}" value="{l}"> {escape(label)}</label>'
   ans='①②③④'[int(k)-1]+' '+opts[int(k)-1]+' — '+why
   options+=f'<button data-key="{k}">채점</button> <span role="status"></span>'
  else:
   ans=rest[0];options=f'<textarea aria-label="{j}번 내 답" placeholder="내 답을 적어 보세요. 새로고침하면 사라집니다."></textarea>'
  answers+=f'\n\n**{j}번**　{ans}'
  html+=f'<article><h3>{j}. {escape(q)}</h3>{options}<details><summary>정답과 해설</summary>{escape(ans)}</details></article>'
 full=body+quiz+'\n\n## 정답과 해설'+answers+'\n'
 save(f'wikidocs/{num}.md',full);allmd.append(full)
 nxt=f'{i+1:02}.html' if i<7 else 'career.html'
 render(num,title,f'<nav><a href="index.html">전체 목차</a>　 /　 {num} of 07</nav>'+html+f'<p id="score" aria-live="polite">객관식 5문제 중 0문제 채점</p><nav><a href="index.html">목차</a><a href="{nxt}">다음 학습 →</a></nav>')
career=Path('source/career.md').read_text(encoding='utf8')
save('wikidocs/08.md',career);render('career','진로 설계',md(career))
start="""# 개발자의 첫 프로젝트

어떤 일을 하는 개발자가 되고 싶나요? 궁금한 직무부터 읽어도 좋습니다. 각 장에서 결과를 먼저 예상하고 코드를 따라 실행한 다음, 조건을 하나 바꿔 보세요.

## 수업 방법

한 단원 50분을 기준으로 개념과 사례 10분, 실습 15분, 퀴즈 15분, 진로 발표 10분을 권합니다. 객관식은 각 1점, 서술형은 근거를 포함하면 1점으로 평가합니다. 예시와 달라도 근거가 타당하면 인정합니다.

"""
save('wikidocs/00.md',start+toc+'* 08　진로별 포트폴리오와 모의 면접\n')
save('full.md',start+toc+'\n\n'+'\n\n'.join(allmd+[career]))
cards+=card(8,'진로 설계','나의 첫 포트폴리오','4주 팀 프로젝트와 모의 면접으로 준비해요.','career')
render('index','목차','''<section><div><b>●　소프트웨어 진로 탐구</b><h1>어떤 <mark>개발자</mark>가<br>되고 싶나요?</h1><p>학교에서 만나는 문제를 코드로 풀어 보세요.<br>7가지 실습과 퀴즈 70문제로 내 적성을 찾아봐요.</p><a class="cta" href="01.html">첫 수업 시작하기　→</a></div><img src="lab.svg" alt="코드 편집기와 터미널이 열린 노트북"></section>
<div class="bar" id="course"><h2>학습 목차</h2><small>관심 있는 직무부터 시작하세요.</small></div><div class="grid">'''+cards+'''</div><p class="notice">객관식은 브라우저에서 채점합니다. 답안은 저장되지 않으니 창을 닫기 전에 필요한 내용을 따로 기록하세요.</p>''')
