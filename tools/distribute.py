"""Build macOS arm64 archives from the local BloodKit tree. No registry uploads."""
import base64
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess as sp
import sys
import tempfile
import zipfile

root = Path(__file__).resolve().parents[1]
version = "0.1.0"
tag = "py3-none-macosx_15_0_arm64"
url = "https://github.com/luizsdev/BloodKit"
dist = root / "dist"
info = f"bloodkit-{version}.dist-info"
runtime = Path(os.environ.get("BLOOD_HOME", Path.home() / ".blood")) / "default"

if sys.platform != "darwin" or platform.machine() != "arm64":
    sys.exit("Build on Apple Silicon macOS.")
if not sp.check_output(["blood", "--version"], text=True).startswith("blood 0.0.23 "):
    sys.exit("Use Blood 0.0.23.")
if "--use-existing" not in sys.argv:
    sp.run([sys.executable, root / "tools/build_node.py"], check=True,
           env=dict(os.environ, MACOSX_DEPLOYMENT_TARGET="15.0", BLOOD_CPU="generic"))
dist.mkdir(exist_ok=True)
wheel = dist / f"bloodkit-{version}-{tag}.whl"
package = dist / f"bloodkit-{version}.tgz"
files = {}
notices = {"LICENSE": (root / "LICENSE").read_bytes()}
for name in ["LICENSE", "THIRD-PARTY-NOTICES.md", "UNICODE-LICENSE.txt"]:
    notices["Blood/" + name] = (runtime / name).read_bytes()
for name, contents in notices.items():
    files[f"{info}/licenses/{name}"] = contents

with tempfile.TemporaryDirectory() as tmp:
    stage = Path(tmp)
    for name, contents in notices.items():
        dst = stage / name
        dst.parent.mkdir(exist_ok=True)
        dst.write_bytes(contents)
    (stage / "package.json").write_text(json.dumps({
        "name": "bloodkit", "version": version, "license": "MIT",
        "description": "BloodKit for Apple Silicon on macOS 15 or later",
        "repository": "git+" + url + ".git", "os": ["darwin"], "cpu": ["arm64"],
        "engines": {"node": ">=20"}, "main": "index.js",
    }, indent=2))
    exports = []
    for src in sorted((root / "packages").glob("*/lib.blood")):
        folder = src.parent
        title, mod = folder.name, folder.name.lower()
        build = folder / "build"
        lib = build / f"lib{mod}.dylib"
        addon = build / "binding.node"
        for binary in (lib, addon):
            meta = sp.check_output(["otool", "-l", binary], text=True)
            if "minos 15.0\n" not in meta or sp.check_output(["lipo", "-archs", binary], text=True).strip() != "arm64":
                sys.exit(f"Unexpected deployment target or architecture for {binary}")
        dest = stage / title
        (dest / "build").mkdir(parents=True)
        for path in [lib, addon]:
            shutil.copy2(path, dest / "build")
        shutil.copy2(folder / "index.js", dest)
        exports.append(f"Object.defineProperty(exports, '{title}', {{ enumerable: true, get: () => require('./{title}') }});")
        source = (folder / f"{mod}.py").read_text().replace("Run ./build.sh first.", "Prebuilt macOS arm64 module.")
        files[f"bloodkit/{mod}.py"] = source.encode()
        files[f"bloodkit/build/{lib.name}"] = lib.read_bytes()
    (stage / "index.js").write_text("\n".join(exports) + "\n")
    (stage / "README.md").write_text(f"# BloodKit\n\nNode.js 20+, macOS 15+ on Apple Silicon.\n\n```js\nconst distance = require('bloodkit/TextDistance');\nconsole.log(distance('kitten', 'sitting')[0]);\n```\n\n[Package directory]({url})\n")
    sp.run(["npm", "pack", "--ignore-scripts", "--silent", "--pack-destination", str(dist)], cwd=stage, check=True)

files["bloodkit/__init__.py"] = f'__version__ = "{version}"\n'.encode()
files[f"{info}/METADATA"] = f"""Metadata-Version: 2.3
Name: bloodkit
Version: {version}
Summary: BloodKit native tools for Apple Silicon on macOS 15 or later
Requires-Python: >=3.9
License: MIT
Project-URL: Repository, {url}

Use from bloodkit.textdistance import distance to compare Unicode strings.
""".encode()
files[f"{info}/WHEEL"] = f"Wheel-Version: 1.0\nGenerator: bloodkit\nRoot-Is-Purelib: false\nTag: {tag}\n".encode()
record = io.StringIO()
writer = csv.writer(record)
with zipfile.ZipFile(wheel, "w", zipfile.ZIP_DEFLATED) as archive:
    for name, contents in files.items():
        digest = base64.urlsafe_b64encode(hashlib.sha256(contents).digest()).decode().rstrip("=")
        writer.writerow([name, "sha256=" + digest, len(contents)])
        archive.writestr(name, contents)
    writer.writerow([f"{info}/RECORD", "", ""])
    archive.writestr(f"{info}/RECORD", record.getvalue())
(dist / "SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in (wheel, package)))
