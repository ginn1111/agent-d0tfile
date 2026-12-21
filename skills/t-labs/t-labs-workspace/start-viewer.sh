#!/usr/bin/env bash
# Start the t-labs eval review viewer.
#
#   ./start-viewer.sh                 # serve on http://localhost:3117 (feedback auto-saves)
#   ./start-viewer.sh --port 8080     # another port
#   ./start-viewer.sh --static        # write a standalone review.html instead of serving
#   ITERATION=2 ./start-viewer.sh     # review iteration-2 (adds iteration-1 as "previous")
#
# Remote machine? The server binds 127.0.0.1 only, so tunnel from your laptop:
#   ssh -L 3117:localhost:3117 <user>@<this-host>   then open http://localhost:3117
set -euo pipefail

WORKSPACE="$(cd "$(dirname "$0")" && pwd)"
VIEWER="$WORKSPACE/eval-viewer/generate_review.py"   # bundled copy, no other paths needed
[ -f "$VIEWER" ] || { echo "missing $VIEWER (copy the eval-viewer/ folder next to this script)" >&2; exit 1; }
ITERATION="${ITERATION:-1}"
RUN_DIR="$WORKSPACE/iteration-$ITERATION"
PORT=3117
STATIC=0

while [ $# -gt 0 ]; do
  case "$1" in
    --port|-p) PORT="$2"; shift 2 ;;
    --static)  STATIC=1; shift ;;
    -h|--help) sed -n '2,10p' "$0"; exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
done

[ -d "$RUN_DIR" ] || { echo "no such iteration: $RUN_DIR" >&2; exit 1; }

ARGS=("$RUN_DIR" --skill-name t-labs)
[ -f "$RUN_DIR/benchmark.json" ] && ARGS+=(--benchmark "$RUN_DIR/benchmark.json")
PREV="$WORKSPACE/iteration-$((ITERATION - 1))"
[ "$ITERATION" -gt 1 ] && [ -d "$PREV" ] && ARGS+=(--previous-workspace "$PREV")

if [ "$STATIC" -eq 1 ]; then
  OUT="$RUN_DIR/review.html"
  python3 "$VIEWER" "${ARGS[@]}" --static "$OUT"
  echo "Wrote $OUT"
  echo "Open it in a browser. 'Submit All Reviews' downloads feedback.json:"
  echo "copy that file to $RUN_DIR/feedback.json"
else
  echo "Serving on http://localhost:$PORT  (Ctrl+C to stop)"
  exec python3 "$VIEWER" "${ARGS[@]}" --port "$PORT"
fi
