"""Build macOS arm64 archives from the local BloodKit tree. No registry uploads."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess as sp
import sys
import tarfile
import tempfile

from node_types import declaration
from pypi_build import pack_wheel, version

root = Path(__file__).resolve().parents[1]
url = "https://github.com/luizsdev/BloodKit"
dist = root / "dist"
runtime = Path(os.environ.get("BLOOD_HOME", Path.home() / ".blood")) / "default"

if sys.platform != "darwin" or platform.machine() != "arm64":
    sys.exit("Build on Apple Silicon macOS.")
if not sp.check_output(["blood", "--version"], text=True).startswith("blood 0.0.23 "):
    sys.exit("Use Blood 0.0.23.")
if "--use-existing" not in sys.argv:
    sp.run([sys.executable, root / "tools/build_node.py"], check=True,
           env=dict(os.environ, MACOSX_DEPLOYMENT_TARGET="15.0", BLOOD_CPU="generic"))
dist.mkdir(exist_ok=True)
package = dist / f"bloodkit-{version}.tgz"
notices = {"LICENSE": (root / "LICENSE").read_bytes()}
for name in ["LICENSE", "THIRD-PARTY-NOTICES.md", "UNICODE-LICENSE.txt"]:
    notices["Blood/" + name] = (runtime / name).read_bytes()

with tempfile.TemporaryDirectory() as tmp:
    stage = Path(tmp)
    for name, contents in notices.items():
        dst = stage / name
        dst.parent.mkdir(exist_ok=True)
        dst.write_bytes(contents)
    readme = (root / "tools/npm-README.md").read_text()
    if not readme.strip():
        sys.exit("The npm README is empty.")
    (stage / "package.json").write_text(json.dumps({
        "name": "bloodkit", "version": version, "license": "MIT",
        "readme": readme, "readmeFilename": "README.md",
        "homepage": url + "#readme",
        "description": "BloodKit for Apple Silicon on macOS 15 or later",
        "repository": "git+" + url + ".git", "os": ["darwin"], "cpu": ["arm64"],
        "engines": {"node": ">=20"}, "main": "index.js", "types": "index.d.ts",
    }, indent=2))
    exports = []
    members = []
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
        types = folder / "index.d.ts"
        if not types.exists() or types.read_text() != declaration(folder):
            sys.exit(f"Stale types for {title}. Run python3 tools/node_types.py")
        shutil.copy2(types, dest)
        members.append(f"  readonly {title}: typeof import('./{title}');")
        exports.append(f"Object.defineProperty(exports, '{title}', {{ enumerable: true, get: () => require('./{title}') }});")
    (stage / "index.js").write_text("\n".join(exports) + "\n")
    (stage / "index.d.ts").write_text(
        "declare const kit: {\n" + "\n".join(members) + "\n};\nexport = kit;\n")
    (stage / "README.md").write_text(readme)
    sp.run(["npm", "pack", "--ignore-scripts", "--silent", "--pack-destination", str(dist)], cwd=stage, check=True)

with tarfile.open(package) as packed:
    manifest = json.load(packed.extractfile("package/package.json"))
    if (manifest.get("readmeFilename") != "README.md" or manifest.get("readme") != readme
            or packed.extractfile("package/README.md").read() != readme.encode()):
        sys.exit("Packed README and npm metadata must match.")

wheel = dist / pack_wheel(dist, root / "packages")
(dist / "SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in (wheel, package)))
