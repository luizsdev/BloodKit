#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ "${1:-}" = "--node" ]; then
    python3 tools/build_node.py
    node tools/check_node.js
else
    for dir in packages/*; do
        "$dir/build.sh"
    done
fi
python3 - <<'PY'
import runpy
import sys
from pathlib import Path

if not __debug__:
    raise SystemExit("Enable Python assertions to run checks")
for example in sorted(Path("packages").glob("*/example.py")):
    sys.path.insert(0, str(example.parent.resolve()))
    runpy.run_path(str(example))
    sys.path.pop(0)
PY
cd packages/LineIndex
cc -std=c11 -Wall -Wextra -Ibuild example.c -Lbuild -llineindex -Wl,-rpath,"$PWD/build" -o build/example
./build/example
