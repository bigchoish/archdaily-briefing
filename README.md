# ArchDaily 브리핑 (사내 배포판)

매일 아침(평일) ArchDaily 신규 게시물을 요약해 보여 주는 정적 사이트입니다. 로그인 없이 누구나 열람하며, 최근 7일치만 남습니다.

- 주소: https://bigchoish.github.io/archdaily-briefing/
- 갱신 ①: GitHub Actions(`fetch-feed`)가 평일 06:17·08:17 KST에 ArchDaily RSS를 받아 `feed/latest.json`으로 커밋합니다. 빠진 날은 Actions 탭 → fetch-feed → **Run workflow**로 수동 실행합니다.
- 갱신 ②: Claude 예약 작업이 평일 09:38 KST에 그 파일을 읽어 요약하고 `days/` 폴더를 커밋하면 GitHub Pages가 자동 반영합니다.

## 파일
| 파일 | 역할 |
|---|---|
| `index.html` | 사이트 전체 |
| `days/index.json` | 표시할 날짜 목록, 최신순 최대 7개 |
| `days/YYYY-MM-DD.json` | 그날의 카드 목록 (7일이 지나면 예약 작업이 삭제). 카드: `id, sec(A·B·C), url, title, title_ko, cat, date, summary, ref, img, prev, region(KR·ASIA·'')` |
| `weeks/index.json` | 주간 결산 목록 `{"weeks":[{"id":"2026-W49","label":"12.01–12.05"}]}`, 최신순 최대 4개 |
| `weeks/YYYY-Www.json` | 금요일 예약 작업이 만드는 주간 결산 `{range, summary, picks[카드+note]}` |
| `feed/latest.json` | 최신 RSS에서 요약에 필요한 항목만 뽑은 것 (Actions가 덮어씀) |
| `scripts/fetch_feed.py` | RSS → JSON 변환기, `test_fetch_feed.py`가 그 검사 |
