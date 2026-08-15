# 학급 전달사항 사이트

정적 사이트입니다. `notices.json` 을 고치고 빌드하면 `index.html` 이 새로 만들어집니다.

```
class-notice/
├── notices.json      ← 평소에 여기만 수정
├── template.html     ← 디자인. 바꿀 일 거의 없음
├── build.py          ← 빌드 스크립트 (표준 라이브러리만 사용)
├── index.html        ← 생성 결과물. 직접 수정하지 마세요
└── .vscode/tasks.json
```

## 매일 쓰는 흐름

1. `notices.json` 수정
2. `Cmd + Shift + B` → 빌드
3. 커밋 후 push → 1분 내 사이트 반영

작성하면서 결과를 바로 보고 싶으면:

```bash
python3 build.py --watch
```

`http://localhost:8000` 에 접속해 두면 JSON을 저장하는 순간 브라우저가 알아서 새로고침됩니다.

VS Code에서는 `Cmd + Shift + P` → `Tasks: Run Task` 에 세 가지가 등록되어 있습니다.

| 작업 | 내용 |
|---|---|
| 사이트 빌드 | `index.html` 생성 (`Cmd + Shift + B`) |
| 미리보기 (자동 새로고침) | 빌드 + 로컬 서버 |
| GitHub에 배포 | 빌드 + add/commit/push 한 번에 |

## 공지 항목 형식

```json
{
  "date": "2026-08-17",
  "due": "2026-08-21",
  "tag": "수행평가",
  "title": "국어 발표 수행평가 순서 확정",
  "body": "첫째 줄\n둘째 줄",
  "items": ["발표 대본", "USB"]
}
```

| 키 | 필수 | 설명 |
|---|---|---|
| `date` | O | 올린 날짜. `YYYY-MM-DD` |
| `title` | O | 제목 |
| `due` | | 시험·제출 일자. 넣으면 D-day가 자동 계산됩니다 |
| `tag` | | 분류. 상단 탭이 자동으로 만들어집니다 |
| `body` | | 본문. 줄바꿈은 `\n` |
| `items` | | 준비물 체크리스트 |
| `urgent` | | `true` 면 강조. D-3 이내는 지정하지 않아도 자동 강조 |

목록 순서는 신경 쓰지 않아도 됩니다. `date` 기준 최신순으로 정렬됩니다.

빌드할 때 날짜 형식이나 빠진 항목을 검사하므로, 오타가 있으면 어느 공지의 어떤 부분인지 알려주고 멈춥니다.

## 처음 한 번만 하는 설정

```bash
cd class-notice
git init
git add -A
git commit -m "첫 배포"
git branch -M main
git remote add origin https://github.com/사용자명/저장소이름.git
git push -u origin main
```

GitHub 저장소 → Settings → Pages → Source 를 `main` / `(root)` 로 지정하면
`https://사용자명.github.io/저장소이름/` 에서 열립니다.
