# ArchDaily 브리핑 (사내 배포판)

매일 아침(평일) ArchDaily 신규 게시물을 요약해 보여 주는 정적 사이트입니다. 로그인 없이 누구나 열람하며, 최근 7일치만 남습니다.

- 주소: https://bigchoish.github.io/archdaily-briefing/
- 갱신: Claude 예약 작업이 평일 오전에 `days/` 폴더를 커밋하면 GitHub Pages가 자동 반영합니다.

## 파일
| 파일 | 역할 |
|---|---|
| `index.html` | 사이트 전체 |
| `days/index.json` | 표시할 날짜 목록, 최신순 최대 7개 |
| `days/YYYY-MM-DD.json` | 그날의 카드 목록 (7일이 지나면 예약 작업이 삭제) |
