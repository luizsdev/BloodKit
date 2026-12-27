"""Verify local PyPI archives and run all Python examples in a disposable environment."""
import base64
import csv
import hashlib
import io
import os
from pathlib import Path
import re
import subprocess as sp
import sys
import tarfile
import tempfile
import zipfile

root = Path(__file__).resolve().parents[1]
version = (root / "tools/version.txt").read_text().strip()
dist = root / "dist/pypi"
name = f"bloodkit-{version}"
wheel = dist / f"{name}-py3-none-macosx_15_0_arm64.whl"
examples = sorted((root / "packages").glob("*/example.py"))
if not __debug__ or len(examples) != 46:
    sys.exit("Run with assertions enabled and all 46 modules present.")
readme = (root / "tools/pypi-README.md").read_bytes()
with zipfile.ZipFile(wheel) as z, tarfile.open(dist / f"{name}.tar.gz") as src:
    meta = z.read(f"{name}.dist-info/METADATA")
    assert meta == src.extractfile(f"{name}/PKG-INFO").read()
    assert meta.split(b"\n\n", 1)[1] == readme == src.extractfile(f"{name}/README.md").read()
    record = f"{name}.dist-info/RECORD"
    rows = list(csv.reader(io.StringIO(z.read(record).decode())))
    assert len(rows) == len(z.namelist()) == len(set(z.namelist()))
    assert set(z.namelist()) == {row[0] for row in rows}
    for path, digest, size in rows:
        if path == record:
            assert not digest and not size
            continue
        content = z.read(path)
        assert int(size) == len(content)
        assert digest == "sha256=" + base64.urlsafe_b64encode(hashlib.sha256(content).digest()).decode().rstrip("=")
    for example in examples:
        mod = example.parent.name.lower()
        assert f"bloodkit/build/lib{mod}.dylib" in z.namelist()
        assert src.extractfile(f"{name}/packages/{example.parent.name}/example.py").read() == example.read_bytes()
with tempfile.TemporaryDirectory() as tmp:
    py = Path(tmp) / "env/bin/python"
    sp.run([sys.executable, "-m", "venv", "--without-pip", py.parents[1]], check=True)
    sp.run([sys.executable, "-m", "pip", "--isolated", "--python", py, "install",
            "--no-index", "--no-cache-dir", "--no-deps", wheel], check=True, cwd=tmp)
    checks = ["import bloodkit, importlib.metadata as md",
              f"assert bloodkit.__version__ == md.version('bloodkit') == '{version}'",
              re.search(r"```python\n(.*?)```", readme.decode(), re.S).group(1)]
    for example in examples:
        checks.append(example.read_text().replace("from ", "from bloodkit.", 1))
    sp.run([py, "-I", "-c", "\n".join(checks)], check=True, cwd=tmp,
           env=dict(os.environ, PATH="/usr/bin:/bin", PYTHONPATH=""))
print("Verified wheel RECORD, sdist metadata, README and 46 installed modules.")
