#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
log=/tmp/atlas-server.log
ready() {
  python3 - <<'PY'
from urllib.request import urlopen
try:
    with urlopen('http://127.0.0.1:8765/',timeout=1) as r:
        assert b'ResearchAtlasDemo' in r.read()
except Exception:
    raise SystemExit(1)
PY
}
if ! ready; then
  nohup python3 -u .devcontainer/serve.py >"$log" 2>&1 </dev/null &
  pid=$!
  for i in {1..20}; do
    sleep 0.2
    ready && break
    kill -0 "$pid" 2>/dev/null || break
  done
  if ! ready; then
    echo "图谱启动失败，请检查 $log"
    tail -5 "$log"
    exit 1
  fi
fi
if [ -n "${CODESPACE_NAME:-}" ]; then
  url="https://${CODESPACE_NAME}-8765.${GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN:-app.github.dev}/"
  echo "请确认 Ports 中 8765 为 Private。图谱地址 $url"
  if command -v code >/dev/null; then code --openExternal "$url" || true; fi
else
  echo 'http://127.0.0.1:8765/'
fi
