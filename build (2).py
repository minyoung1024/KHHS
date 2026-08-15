#!/usr/bin/env python3
"""
학급 전달사항 사이트 빌드 스크립트

  python3 build.py           notices.json -> index.html 생성
  python3 build.py --watch   파일 변경을 감지해 자동 재생성 + 로컬 서버 실행

표준 라이브러리만 사용합니다. 설치할 것 없습니다.
"""

import argparse
import html
import json
import re
import sys
import threading
import time
from datetime import datetime, timezone, timedelta
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "notices.json"
TPL = ROOT / "template.html"
OUT = ROOT / "index.html"

KST = timezone(timedelta(hours=9))
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

BUILD_ID = "0"

LIVE_RELOAD = """
<script>
(async function poll(){
  let cur = null;
  for(;;){
    try{
      const v = await (await fetch("/__version", {cache:"no-store"})).text();
      if (cur === null) cur = v;
      else if (v !== cur) location.reload();
    }catch(e){}
    await new Promise(r => setTimeout(r, 700));
  }
})();
</script>
"""


class BuildError(Exception):
    pass


def check_date(value, where):
    if not DATE_RE.match(value):
        raise BuildError(f"{where}: 날짜는 YYYY-MM-DD 형식이어야 합니다 (입력값: {value!r})")
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError:
        raise BuildError(f"{where}: 존재하지 않는 날짜입니다 ({value})")


def load_data():
    if not DATA.exists():
        raise BuildError(f"{DATA.name} 파일이 없습니다.")

    try:
        raw = json.loads(DATA.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise BuildError(
            f"{DATA.name} 문법 오류 — {e.lineno}번째 줄: {e.msg}\n"
            f"   쉼표를 빠뜨렸거나 마지막 항목 뒤에 쉼표가 남아있는지 확인하세요."
        )

    class_name = raw.get("class_name", "우리 반")
    notices = raw.get("notices", [])
    if not isinstance(notices, list):
        raise BuildError("notices 는 대괄호로 감싼 목록이어야 합니다.")

    for i, n in enumerate(notices, 1):
        where = f"{i}번째 공지"
        for key in ("date", "title"):
            if not n.get(key):
                raise BuildError(f"{where}: '{key}' 항목이 비어 있습니다.")
        check_date(n["date"], where)
        if n.get("due"):
            check_date(n["due"], where + " (due)")
        if n.get("items") and not isinstance(n["items"], list):
            raise BuildError(f"{where}: items 는 대괄호로 감싼 목록이어야 합니다.")

    return class_name, notices


def build(dev=False):
    global BUILD_ID

    class_name, notices = load_data()
    template = TPL.read_text(encoding="utf-8")
    built = datetime.now(KST).strftime("%Y.%m.%d %H:%M")

    page = (
        template
        .replace("__CLASS_JSON__", json.dumps(class_name, ensure_ascii=False))
        .replace("__NOTICES_JSON__", json.dumps(notices, ensure_ascii=False, indent=2))
        .replace("__BUILT_JSON__", json.dumps(built))
        .replace("__TITLE__", html.escape(f"{class_name} 전달사항"))
    )

    if dev:
        page = page.replace("</body>", LIVE_RELOAD + "</body>")

    OUT.write_text(page, encoding="utf-8")
    BUILD_ID = str(time.time())

    upcoming = sum(1 for n in notices if n.get("due"))
    print(f"  {OUT.name} 생성 · 공지 {len(notices)}건 (일정 포함 {upcoming}건) · {built}")


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/__version"):
            body = BUILD_ID.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *args):
        pass


def watch(port):
    server = ThreadingHTTPServer(
        ("127.0.0.1", port), partial(Handler, directory=str(ROOT))
    )
    threading.Thread(target=server.serve_forever, daemon=True).start()
    print(f"  http://localhost:{port} 에서 확인하세요. 종료는 Ctrl+C\n")

    watched = [DATA, TPL]
    stamps = {p: p.stat().st_mtime for p in watched if p.exists()}

    try:
        while True:
            time.sleep(0.4)
            changed = False
            for p in watched:
                if not p.exists():
                    continue
                m = p.stat().st_mtime
                if stamps.get(p) != m:
                    stamps[p] = m
                    changed = True
            if changed:
                print(f"[{datetime.now(KST):%H:%M:%S}] 변경 감지")
                try:
                    build(dev=True)
                except BuildError as e:
                    print(f"  오류: {e}")
    except KeyboardInterrupt:
        print("\n종료했습니다.")
        server.shutdown()


def main():
    ap = argparse.ArgumentParser(description="학급 전달사항 사이트 빌드")
    ap.add_argument("--watch", action="store_true", help="자동 재생성 + 로컬 서버")
    ap.add_argument("--port", type=int, default=8000)
    args = ap.parse_args()

    try:
        build(dev=args.watch)
    except BuildError as e:
        print(f"오류: {e}", file=sys.stderr)
        sys.exit(1)

    if args.watch:
        watch(args.port)


if __name__ == "__main__":
    main()
