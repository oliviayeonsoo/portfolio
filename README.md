# 공연수 포트폴리오

https://oliviayeonsoo.github.io/portfolio/

PC와 모바일이 같은 주소를 쓰고, 화면 너비에 맞춰 배치가 바뀐다.

## 고치는 법

1. 홈 화면 글은 `build/home.py`, 프로젝트 상세 글은 `build/projects.json`에서 고친다.
2. `python3 build/build.py`를 돌리면 모든 페이지가 새로 만들어진다. `index.html`은 직접 고치지 않는다.
3. 커밋해서 `main`에 올리면 1~2분 뒤 사이트에 반영된다.

| 위치 | 내용 |
| --- | --- |
| `assets/style.css`, `assets/main.js` | 디자인과 움직임 |
| `assets/img` | 표지, 프로필, 행사 사진, 로고 |
| `assets/slides/<프로젝트>` | 발표자료 (01.webp부터 순서대로) |
| `build/stage.json` | 책장과 타임라인에서 책이 놓이는 자리 |

글꼴: Pretendard(SIL OFL), NEXON Lv1 Gothic, Noto Sans JP(SIL OFL)
