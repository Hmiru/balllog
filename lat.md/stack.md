# 기술 스택

블로그를 만들고 운영하는 데 쓰는 도구를 정리한다. 분석 코드와 글을 한 파일에 두고 정적 사이트로 배포하는 구성을 기본으로 한다.

## 사이트 생성기

사이트는 Quarto로 만든다. Quarto는 qmd 파일 안에서 Python 코드를 실행하고 그 결과 그림과 표를 글에 바로 넣는다.

분석과 글이 한 파일에 있어서 숫자를 고치면 그림과 본문이 같이 바뀐다. freeze 옵션을 auto로 두면 이미 실행한 글은 다시 계산하지 않아서 배포할 때 데이터를 다시 내려받지 않아도 된다. 블로그 목록, RSS, 태그, 다크 모드가 기본으로 들어 있어 직접 만들 부분이 적다. 화면을 직접 꾸미는 일이 많아지면 Astro로 옮길 수 있지만 처음에는 필요하지 않다.

## 분석 환경

Python 환경은 uv로 관리하고 [[pyproject.toml]]과 uv.lock을 저장소에 넣는다.

처음 받은 컴퓨터에서는 uv sync를 실행한 다음 uv run python -m ipykernel install --sys-prefix --name ballog 명령으로 가상환경 안에 ballog 커널을 등록한다. 글 머리말에 jupyter 값으로 ballog를 적어야 이 커널로 코드가 실행된다. Quarto는 이 값을 프로젝트 설정이나 폴더 메타데이터에서 읽지 않는다. 야구 데이터는 pybaseball로 Baseball Savant의 투구 단위 데이터를 내려받는다. 축구 이벤트 데이터는 statsbombpy로 읽고, SkillCorner 트래킹 데이터처럼 형식이 다른 데이터를 같은 좌표계로 맞출 때는 kloppy를 쓴다.

경기장 그림은 mplsoccer로 그리고 SoccerNet 데이터는 SoccerNet 공식 pip 패키지로 받는다. 내려받은 원본은 parquet 파일로 저장하고 DuckDB로 SQL 질의를 한다. 원본 데이터는 용량과 라이선스 문제가 있어서 저장소에 넣지 않는다. 데이터별 조건은 [[data]]에 적었다.

## 시각화

기본 그림은 matplotlib과 mplsoccer로 만든 정적 이미지다. 글의 첫 코드 셀에서 [[src/ballog/style.py#use_style]]를 부르면 assets/fonts 폴더의 Pretendard 글꼴과 공통 그림 설정이 적용된다. 그림 안의 출처 문구는 [[src/ballog/style.py#credit]]로 넣는다. 독자가 마우스로 값을 확인하면 좋은 그림에는 Plotly를 쓴다. 그림의 언어 처리는 [[i18n#그림의 언어]]를 따른다.

## 배포

로컬에서는 uv run quarto preview로 확인하고 uv run quarto render로 전체를 만든다.

배포는 [[.github/workflows/publish.yml]]이 main 브랜치에 올라온 내용을 GitHub Pages로 올린다. 사이트 주소는 https://hmiru.github.io/balllog/ 이고 언어별 목록 페이지마다 RSS 피드가 만들어진다. 계산은 로컬에서 끝내고 freeze 결과를 커밋하기 때문에 Actions에서는 데이터 패키지를 설치하지 않아도 된다. 댓글은 GitHub Discussions를 쓰는 giscus로 붙이고, 방문 통계는 쿠키를 쓰지 않는 GoatCounter를 쓸 계획이다. 댓글과 통계는 아직 붙이지 않았다. 도메인은 하나로 두고 언어는 경로로 나눈다.

## 글쓰기 보조 도구

원고 초안과 영어 번역 초안에는 Claude Code를 쓰고, 프로젝트 지식은 이 lat.md 폴더에 둔다. 지표 정의, 데이터 출처, 연재 목록을 여기에 적어 두면 새 글을 쓸 때 에이전트가 같은 정의를 찾아 쓴다. 분석 코드에는 관련 절을 가리키는 @lat 주석을 달고, 글을 올리기 전에 lat check로 링크가 깨지지 않았는지 확인한다. 한국어 문장은 humanize-korean 스킬로 한 번 더 다듬는다.
