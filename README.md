# become_a_SoftwareDeveloper · 개발자의 첫 프로젝트

[![첫 화면: 축제 예약 앱의 부분을 누르면 담당 직무가 나온다](docs/preview.jpg)](https://nabilera1.github.io/become_a_SoftwareDeveloper/docs/index.html)

**[학습 사이트 열기](https://nabilera1.github.io/become_a_SoftwareDeveloper/docs/index.html)** | [코드 실험실](https://nabilera1.github.io/become_a_SoftwareDeveloper/docs/lab.html) | [직무 사전](https://nabilera1.github.io/become_a_SoftwareDeveloper/docs/jobs.html) | [적성 찾기](https://nabilera1.github.io/become_a_SoftwareDeveloper/docs/finder.html) | [도구 시작하기](https://nabilera1.github.io/become_a_SoftwareDeveloper/docs/tools.html) | [용어 사전](https://nabilera1.github.io/become_a_SoftwareDeveloper/docs/glossary.html)

초보자가 제품의 요구 사항에 맞춰 기술을 선택하고 그 이유를 포트폴리오로 설명하는 한국어 수업 자료입니다.

[통합 교재](full.md) · [목차](wikidocs/00.md) · [진로별 프로젝트](wikidocs/08.md) · [실습 파일](examples/) · [직무별 예제 코드](examples/lab/)

| 단원 | 직무와 실습 |
|---|---|
| [01 개발 생태계](wikidocs/01.md) | 백엔드 · 동아리 신청 규칙 |
| [02 목적별 기술 선택](wikidocs/02.md) | 프론트엔드 · 축제 공연 검색 |
| [03 기술 통계](wikidocs/03.md) | 데이터 분석 · 가상 공고 집계 |
| [04 기업 사례](wikidocs/04.md) | 모바일과 QA · 중복 예약 방지 |
| [05 무료와 유료](wikidocs/05.md) | 클라우드 · 가상 요금 계산 |
| [06 서비스 구조](wikidocs/06.md) | 풀스택 · 급식 데이터 조회 |
| [07 기술 동향](wikidocs/07.md) | 테스트 자동화 · AI 코드 검증 |

## 사이트에 있는 것

| 쪽 | 내용 |
|---|---|
| 수업 7단원 | 개념, 웹에서 실행하는 실습, 퀴즈 10문제, 포트폴리오 과제. 내 답을 한 번에 복사해 제출할 수 있습니다. |
| 코드 실험실 | 직무별 예제 17개. 눈여겨볼 곳, 기본·응용·심화 미션, 생각할 문제가 함께 있습니다. |
| 직무 사전 | 직무 12가지의 하루, 쓰는 기술, 이어지는 과목, 연습 코드 |
| 적성 찾기 | 질문 7개로 먼저 체험할 직무 추천 (수업용 탐색 활동이며 심리 검사가 아닙니다) |
| 도구 시작하기 | 설치, 터미널, Git, 오류 메시지 읽기, AI에게 질문하기, README·버그 보고서 틀 |
| 용어 사전 | 용어 62개를 쉬운 말과 예시로 |

파이썬은 브라우저 안에서 실행합니다(Pyodide). 처음 실행할 때 인터넷 연결이 필요합니다. `examples/lab/meal_server.py`는 서버를 켜는 예제라 내 컴퓨터에서 실행합니다.

## GitHub Pages에 게시하기

로컬 미리보기는 저장소 최상위 폴더에서 `python -m http.server`를 실행하고 http://localhost:8000/docs/ 를 여세요. 파일을 직접 열면 파이썬 실행 기능이 동작하지 않습니다. 게시할 때는 docs 폴더 전체를 main 브랜치에 포함하고 Settings → Pages → Build and deployment → Deploy from a branch에서 main과 /docs를 선택해 저장합니다. [공식 안내](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

게시 후 예상 주소는 https://nabilera1.github.io/become_a_SoftwareDeveloper/ 입니다. 사이트는 정답과 해설을 포함한 자율 학습용입니다. 성적을 전송하거나 저장하지 않습니다.

## 위키독스 원고

wikidocs/00.md부터 12.md까지 순서대로 사용합니다. 각 파일 첫 줄을 페이지 제목으로 쓰고 나머지 Markdown을 본문에 붙여 넣습니다. 목차에 적힌 파일명은 발행하면서 실제 페이지 링크로 바꾸세요. 미리보기에서 표, 코드 들여쓰기, 정답 구분을 확인하세요. 시험으로 사용할 경우 ‘정답과 해설’ 아래를 별도 교사용 페이지로 분리하세요.

## 교재 수정

Python 3.10 이상에서 `python -m pip install Markdown` 후 `python build.py`를 실행합니다. 빌드할 때 예제를 실제로 실행해 예상 결과를 만들므로, 코드에 오류가 있으면 만들기가 멈춥니다.

| 고칠 것 | 파일 |
|---|---|
| 단원의 개념 설명과 문항 | source/book.json, source/labs.txt |
| 포트폴리오와 모의 면접 | source/career.md |
| 직무별 예제 코드 / 설명과 미션 | examples/lab/ / source/lab.json |
| 직무 사전, 적성 찾기 질문 | source/jobs.json, source/finder.json |
| 도구 시작하기, 용어 사전 | source/tools.md, source/glossary.txt |
| 화면 모양, 동작 | docs/style.css, docs/*.js |

docs의 HTML과 finder-data.js, examples/01~07, wikidocs, full.md는 다시 만들 때 덮어씁니다.

기술 사용률은 세계 개발자 설문이며 국내 채용 순위와 다릅니다. 요금과 라이선스는 수업 전에 공식 링크에서 재확인하세요. 실제 기업 내부 시스템에 대한 설명이 아닌 수업용 설계 사례입니다.

저장소 최상위의 index.html은 docs/index.html로 연결합니다. main 브랜치의 /(root)를 게시해도 교재로 이동합니다.

## 저자 연락처

김동균(nabilera1@naver.com)  
웹사이트 : [teacher.wikidocs.net](https://teacher.wikidocs.net/)  
블로그 : [blog.naver.com/nabilera1](https://blog.naver.com/nabilera1)
