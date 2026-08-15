# 학급 전달사항 사이트

브라우저에서 공지를 수정하고 바로 게시할 수 있습니다. 컴퓨터에 아무것도 설치할 필요가 없습니다.

```
notices.json    공지 데이터. 관리 페이지가 이 파일을 고칩니다
index.html      학생들이 보는 페이지
admin.html      선생님이 쓰는 관리 페이지
```

## 설치

세 파일을 GitHub 저장소 최상단에 올립니다. GitHub 웹에서 `Add file` → `Upload files` 로 드래그하면 됩니다.

저장소 → Settings → Pages → Source 를 `main` / `(root)` 으로 두면 완료입니다.

| 주소 | 용도 |
|---|---|
| `https://아이디.github.io/저장소이름/` | 학생용 |
| `https://아이디.github.io/저장소이름/admin.html` | 관리용 |

## 토큰 만들기 (처음 한 번)

관리 페이지가 GitHub에 파일을 저장하려면 토큰이 필요합니다.

발급 페이지로 바로 갑니다. 주소창에 붙여넣으세요.

```
https://github.com/settings/personal-access-tokens/new
```

메뉴로 찾아가려면 오른쪽 위 프로필 사진 → Settings → **왼쪽 사이드바를 맨 아래까지 스크롤** →
Developer settings → Personal access tokens → Fine-grained tokens 입니다.
Developer settings 는 사이드바 제일 마지막 항목이라 눈에 잘 띄지 않습니다.

발급 페이지에서 설정할 것:

1. **Token name** — `class-notice` 처럼 알아볼 이름
2. **Expiration** — 학기 말 정도로 (최대 1년)
3. **Repository access** → Only select repositories → 이 저장소 선택
4. **Permissions** → Repository permissions → 목록에서 **Contents** 를 찾아 `Read and write` 로 변경
5. 맨 아래 **Generate token**
6. 화면에 뜬 `github_pat_...` 문자열 복사 (창을 닫으면 다시 볼 수 없습니다)

Permissions 목록이 길어서 Contents 를 찾기 어려우면 `Ctrl + F` 로 검색하세요.
Contents 하나만 Read and write 면 되고, 나머지는 건드리지 않습니다.

## 사용법

1. `admin.html` 접속
2. 아이디·저장소 이름은 주소에서 자동으로 채워집니다. 토큰만 붙여넣고 **불러오기**
3. 공지를 추가하거나 고침
4. **저장하고 게시** → 1분 내 학생용 페이지에 반영

본인 노트북에서만 쓴다면 토큰 저장 체크박스를 켜두세요. 다음부터는 불러오기만 누르면 됩니다.
학교 공용 컴퓨터에서는 체크하지 마세요.

## 알아둘 점

- 관리 페이지 주소는 누구나 열 수 있지만, **토큰이 없으면 아무것도 저장할 수 없습니다.** 실제 잠금장치는 토큰입니다
- 토큰을 실수로 어딘가에 붙여넣었다면 GitHub에서 해당 토큰을 삭제하고 새로 만드세요
- 공지 목록은 올린 날짜 기준 최신순으로 자동 정렬됩니다
- 마감일을 넣으면 D-day가 자동 계산되고, D-3 이내는 빨간색으로 강조됩니다
- 저장 이력은 GitHub 커밋으로 남으므로 실수로 지워도 복구할 수 있습니다

## 로컬에서 확인하고 싶을 때

`index.html` 은 `notices.json` 을 불러오기 때문에 파일을 더블클릭하면 열리지 않습니다.
폴더에서 아래 명령을 실행한 뒤 `http://localhost:8000` 으로 접속하세요.

```
python -m http.server 8000
```
