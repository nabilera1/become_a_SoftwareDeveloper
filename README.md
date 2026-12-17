# become_a_SoftwareDeveloper · 개발자의 첫 프로젝트

초보자가 제품의 요구 사항에 맞춰 기술을 선택하고 그 이유를 포트폴리오로 설명하는 한국어 수업 자료입니다.

[통합 교재](full.md) · [목차](wikidocs/00.md) · [진로별 프로젝트](wikidocs/08.md) · [실습 파일](examples/)

| 단원 | 직무와 실습 |
|---|---|
| [01 개발 생태계](wikidocs/01.md) | 백엔드 · 동아리 신청 규칙 |
| [02 목적별 기술 선택](wikidocs/02.md) | 프론트엔드 · 축제 공연 검색 |
| [03 기술 통계](wikidocs/03.md) | 데이터 분석 · 가상 공고 집계 |
| [04 기업 사례](wikidocs/04.md) | 모바일과 QA · 중복 예약 방지 |
| [05 무료와 유료](wikidocs/05.md) | 클라우드 · 가상 요금 계산 |
| [06 서비스 구조](wikidocs/06.md) | 풀스택 · 급식 데이터 조회 |
| [07 기술 동향](wikidocs/07.md) | 테스트 자동화 · AI 코드 검증 |

## GitHub Pages에 게시하기

로컬 미리보기는 docs/index.html을 여세요. 서버나 인증 키가 필요 없습니다. 게시할 때는 docs 폴더 전체를 main 브랜치에 포함하고 Settings → Pages → Build and deployment → Deploy from a branch에서 main과 /docs를 선택해 저장합니다. [공식 안내](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

게시 후 예상 주소는 https://nabilera1.github.io/become_a_SoftwareDeveloper/ 입니다. 사이트는 정답과 해설을 포함한 자율 학습용입니다. 성적을 전송하거나 저장하지 않습니다.

## 위키독스 원고

wikidocs/00.md부터 08.md까지 순서대로 사용합니다. 각 파일 첫 줄을 페이지 제목으로 쓰고 나머지 Markdown을 본문에 붙여 넣습니다. 목차에 적힌 파일명은 발행하면서 실제 페이지 링크로 바꾸세요. 미리보기에서 표, 코드 들여쓰기, 정답 구분을 확인하세요. 시험으로 사용할 경우 ‘정답과 해설’ 아래를 별도 교사용 페이지로 분리하세요.

## 교재 수정

Python 3.10 이상에서 `python -m pip install Markdown` 후 `python build.py`를 실행합니다. source/book.json은 개념 설명과 기존 문항, source/labs.txt는 실습과 추가 문항, source/career.md는 마지막 진로 과제입니다. 생성된 docs의 HTML, examples, wikidocs 및 full.md는 다시 만들 때 덮어씁니다. 화면 디자인과 채점은 docs/style.css와 docs/quiz.js에서 수정합니다.

기술 사용률은 세계 개발자 설문이며 국내 채용 순위와 다릅니다. 요금과 라이선스는 수업 전에 공식 링크에서 재확인하세요. 실제 기업 내부 시스템에 대한 설명이 아닌 수업용 설계 사례입니다.

저장소 최상위의 index.html은 docs/index.html로 연결합니다. main 브랜치의 /(root)를 게시해도 교재로 이동합니다.
