# ArchDaily 브리핑 (사내 배포판)

매일 아침 ArchDaily 신규 게시물을 요약해 보여 주는 정적 사이트입니다.
- 브리핑: 로그인 없이 누구나 열람 (GitHub Pages)
- 개인 보관함: 이메일 6자리 코드로 로그인, 같은 이메일이면 어느 기기에서나 같은 보관함 (Supabase)

## 파일
| 파일 | 역할 |
|---|---|
| `index.html` | 사이트 전체 (상단 2줄에 Supabase 주소·키 입력) |
| `days/index.json` | 표시할 날짜 목록, 최신순 최대 7개 |
| `days/YYYY-MM-DD.json` | 그날의 카드 목록 (매일 아침 예약 작업이 커밋) |
| `supabase.sql` | 보관함 테이블과 보안 규칙 |

## 설정 순서 (처음 한 번)

### 1. Supabase 프로젝트
1. supabase.com 에서 새 프로젝트를 만듭니다 (리전: Northeast Asia (Seoul)).
2. **SQL Editor** 에 `supabase.sql` 내용을 붙여 넣고 **Run**.
3. **Authentication → Sign In / Providers → Email**: Email 켜기, *Confirm email* 켜 둔 상태 유지.
4. **Authentication → Email Templates → Magic Link** 본문을 아래처럼 바꿉니다 (링크 대신 코드를 보내도록):
   ```html
   <h2>ArchDaily 브리핑 로그인 코드</h2>
   <p>아래 6자리 코드를 입력하세요: <strong>{{ .Token }}</strong></p>
   ```
   **Confirm signup** 템플릿도 같은 내용으로 바꿉니다 (처음 로그인하는 사람은 이 메일을 받습니다).
5. **중요 — 메일 발송(SMTP)**: Supabase 기본 메일 서버는 프로젝트 팀원 주소로만, 시간당 몇 통만 보냅니다. 동료들에게 코드가 가려면
   **Authentication → Emails → SMTP Settings** 에서 외부 SMTP를 연결해야 합니다.
   - 가장 쉬운 방법: Gmail 계정 + 앱 비밀번호 (`smtp.gmail.com`, 포트 465) — 하루 약 500통
   - 또는 Resend 등 메일 발송 서비스(무료 구간 있음)
6. **Project Settings → API** 에서 `Project URL` 과 `anon public` 키를 복사해 `index.html` 상단 두 줄에 붙여 넣습니다.
   (anon 키는 공개해도 되는 키입니다. 남의 보관함은 SQL의 보안 규칙이 막습니다. `service_role` 키는 절대 넣지 마세요.)

### 2. GitHub 저장소와 Pages
1. GitHub에서 새 저장소(예: `archdaily-briefing`)를 **Public** 으로 만듭니다. (무료 계정의 Pages는 공개 저장소만 됩니다)
2. **Add file → Upload files** 로 이 폴더의 파일을 모두 올립니다 (`days` 폴더 포함).
3. **Settings → Pages → Source: Deploy from a branch → main / (root)** 저장.
4. 1~2분 뒤 `https://<아이디>.github.io/archdaily-briefing/` 주소가 생깁니다. 이 주소를 동료들에게 공유합니다.

### 3. 매일 아침 자동 갱신용 토큰
1. GitHub → Settings → Developer settings → **Fine-grained tokens → Generate new token**
2. Repository access: **Only select repositories → 이 저장소 하나**
3. Permissions: **Contents → Read and write** (그 외 권한 없음), 만료일 설정 (예: 1년)
4. 발급된 토큰을 Claude에게 전달하면 아침 예약 작업이 이 저장소에 오늘 JSON을 커밋하도록 바꿉니다.

## (선택) 회사 이메일만 보관 허용
`supabase.sql` 맨 아래 주석의 정책을 회사 도메인으로 바꿔 실행합니다.
