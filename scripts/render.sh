#!/usr/bin/env bash
# teaser-factory/scripts/render.sh <props.json> <out.mp4> [run_dir]
# props.json 없으면 Root의 기본 props(골든 샘플)로 렌더
# run_dir이 주어지면 run_dir/refs, run_dir/clips를 remotion/public/으로 스테이징한 뒤
# 렌더가 끝나면(성공/실패 무관) 스테이징한 디렉토리를 제거한다.
set -euo pipefail
DIR="$(cd "$(dirname "$0")/../remotion" && pwd)"
PROPS="${1:-}"
OUT="${2:-$DIR/out/final.mp4}"
RUN_DIR="${3:-}"
mkdir -p "$(dirname "$OUT")"

staged=()
cleanup() {
  for d in "${staged[@]:-}"; do
    [ -n "$d" ] && rm -rf "$d"
  done
}
trap cleanup EXIT

if [ -n "$RUN_DIR" ]; then
  for sub in refs clips; do
    if [ -d "$RUN_DIR/$sub" ]; then
      rm -rf "$DIR/public/$sub"
      cp -r "$RUN_DIR/$sub" "$DIR/public/$sub"
      staged+=("$DIR/public/$sub")
    fi
  done
fi

cd "$DIR"
export PATH="/opt/homebrew/bin:$PATH"
if [ -n "$PROPS" ]; then
  npx remotion render src/index.ts Teaser "$OUT" --props="$PROPS"
else
  npx remotion render src/index.ts Teaser "$OUT"
fi
echo "rendered: $OUT"
