"""Check local archives with --extract, or exercise full installs locally or with --remote."""
import argparse
from pathlib import Path
import os
import shutil
import subprocess as sp
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
mode = parser.add_mutually_exclusive_group()
mode.add_argument("--remote", action="store_true", help="install from GitHub Releases")
mode.add_argument("--extract", action="store_true", help="test unpacked local files without npm or pip")
parser.add_argument("--version", help="override the archive version")
parser.add_argument("--dist", type=Path, default=root / "dist", help="local archive directory")
args = parser.parse_args()
version = args.version or ("0.1.2" if args.remote else (root / "tools/version.txt").read_text().strip())
prefix = f"https://github.com/luizsdev/BloodKit/releases/download/v{version}/" if args.remote else str(args.dist.resolve()) + "/"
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
    package = prefix + f"bloodkit-{version}.tgz"
    wheel = prefix + f"bloodkit-{version}-py3-none-macosx_15_0_arm64.whl"
    if args.extract:
        target = cwd / "node_modules/bloodkit"
        target.mkdir(parents=True)
        run("tar", "-xzf", package, "--strip-components=1", "-C", target)
        run(sys.executable, "-I", "-m", "zipfile", "-e", wheel, cwd)
        py = sys.executable
    else:
        (cwd / "package.json").write_text('{"private":true}')
        run(npm, "install", "--ignore-scripts", "--no-audit", "--no-fund", "--fetch-retries=1", package)
        run(sys.executable, "-m", "venv", "venv")
        py = cwd / "venv/bin/python"
        run(py, "-m", "pip", "install", "--no-index", "--no-deps", wheel)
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
    if args.extract:
        run(py, "-E", "-s", "-S", "verify.py")
    else:
        run(py, "-I", "verify.py")
    print(f"Checked {len(checks)} modules per runtime.")
