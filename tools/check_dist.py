"""Exercise the packaged examples in a temporary venv and npm project without Blood."""
from pathlib import Path
import os
import shutil
import subprocess as sp
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
version = "0.1.0"
prefix = f"https://github.com/luizsdev/BloodKit/releases/download/v{version}/" if "--remote" in sys.argv else str(root / "dist") + "/"
node = shutil.which("node")
npm = shutil.which("npm")
with tempfile.TemporaryDirectory() as tmp:
    cwd = Path(tmp)
    (cwd / "node").symlink_to(node)
    env = dict(os.environ, PATH=f"{tmp}:/usr/bin:/bin", PYTHONPATH="", PYTHONOPTIMIZE="")
    if shutil.which("blood", path=env["PATH"]):
        sys.exit("Remove Blood from the test PATH.")
    def run(*args):
        sp.run(args, cwd=cwd, env=env, check=True)
    (cwd / "package.json").write_text('{"private":true}')
    run(npm, "install", "--ignore-scripts", "--no-audit", "--no-fund", "--fetch-retries=1", prefix + f"bloodkit-{version}.tgz")
    run(sys.executable, "-m", "venv", "venv")
    py = cwd / "venv/bin/python"
    run(py, "-m", "pip", "install", "--no-index", "--no-deps", prefix + f"bloodkit-{version}-py3-none-macosx_15_0_arm64.whl")
    js = ["const kit = require('bloodkit');"]
    checks = []
    for folder in sorted((root / "packages").glob("*/example.js")):
        title = folder.parent.name
        js.append("{\n" + folder.read_text().replace("require('./index.js')", f"require('bloodkit/{title}')") + "\n}")
        checks.append(folder.with_name("example.py").read_text().replace("from ", "from bloodkit.", 1))
    js.append(f"if (Object.keys(kit).length !== {len(checks)} || kit.TextDistance('abc','ac')[0] !== 1n) throw Error('exports');")
    (cwd / "verify.js").write_text("\n".join(js))
    (cwd / "verify.py").write_text("\n".join(checks))
    run(node, "verify.js")
    run(py, "-I", "verify.py")
    print(f"Checked {len(checks)} installed modules per runtime.")
