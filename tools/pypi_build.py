"""Dependency-free PEP 517 backend for the native BloodKit distribution."""
import base64
import csv
import hashlib
import io
import os
from pathlib import Path
import platform
import subprocess as sp
import sys
import tarfile
import tempfile
import zipfile

root = Path(__file__).resolve().parents[1]
version = (root / "tools/version.txt").read_text().strip()
name = f"bloodkit-{version}"
info = f"{name}.dist-info"
tag = "py3-none-macosx_15_0_arm64"
url = "https://github.com/luizsdev/BloodKit"


def modules():
    folders = sorted(p.parent for p in (root / "packages").glob("*/lib.blood"))
    if len(folders) != 46:
        raise RuntimeError("Expected 46 BloodKit modules")
    return folders


def metadata():
    readme = (root / "tools/pypi-README.md").read_text()
    if not readme.strip():
        raise ValueError("Missing PyPI description")
    return f"""Metadata-Version: 2.4
Name: bloodkit
Version: {version}
Summary: Native image, audio, text and data processing for Apple Silicon on macOS 15+
Requires-Python: >=3.9
License-Expression: MIT
License-File: LICENSE
Classifier: Operating System :: MacOS :: MacOS X
Classifier: Programming Language :: Python :: 3
Project-URL: Homepage, {url}
Project-URL: Documentation, {url}#native-packages
Project-URL: Source, {url}
Project-URL: Issues, {url}/issues
Description-Content-Type: text/markdown

{readme}""".encode()


def build_sdist(sdist_directory, config_settings=None):
    filename = name + ".tar.gz"
    paths = ["pyproject.toml", "LICENSE", "tools/version.txt", "tools/pypi_build.py",
             "tools/pypi-README.md"]
    for folder in modules():
        paths.extend(folder.relative_to(root) / item for item in
                     ("lib.blood", "package.blood", "build.sh", folder.name.lower() + ".py", "example.py"))
    with tarfile.open(Path(sdist_directory) / filename, "w:gz", format=tarfile.PAX_FORMAT) as archive:
        for path in paths:
            archive.add(root / path, f"{name}/{path}", recursive=False)
        for path, data in [("PKG-INFO", metadata()), ("README.md", (root / "tools/pypi-README.md").read_bytes())]:
            entry = tarfile.TarInfo(f"{name}/{path}")
            entry.size = len(data)
            archive.addfile(entry, io.BytesIO(data))
    return filename


def pack_wheel(destination, builds):
    filename = f"{name}-{tag}.whl"
    runtime = Path(os.environ.get("BLOOD_HOME", Path.home() / ".blood")) / "default"
    files = {
        "bloodkit/__init__.py": f'__version__ = "{version}"\n'.encode(),
        f"{info}/METADATA": metadata(),
        f"{info}/WHEEL": f"Wheel-Version: 1.0\nGenerator: bloodkit\nRoot-Is-Purelib: false\nTag: {tag}\n".encode(),
        f"{info}/licenses/LICENSE": (root / "LICENSE").read_bytes(),
    }
    for notice in ("LICENSE", "THIRD-PARTY-NOTICES.md", "UNICODE-LICENSE.txt"):
        files[f"{info}/licenses/Blood/{notice}"] = (runtime / notice).read_bytes()
    for folder in modules():
        mod = folder.name.lower()
        lib = builds / folder.name / "build" / f"lib{mod}.dylib"
        if (sp.check_output(["lipo", "-archs", lib], text=True).strip() != "arm64"
                or "minos 15.0\n" not in sp.check_output(["otool", "-l", lib], text=True)):
            raise RuntimeError(f"Unexpected native target for {lib}")
        source = (folder / f"{mod}.py").read_text().replace("Run ./build.sh first.", "Prebuilt macOS arm64 module.")
        files[f"bloodkit/{mod}.py"] = source.encode()
        files[f"bloodkit/build/{lib.name}"] = lib.read_bytes()
    record = io.StringIO()
    writer = csv.writer(record)
    with zipfile.ZipFile(Path(destination) / filename, "w", zipfile.ZIP_DEFLATED) as archive:
        for path, data in files.items():
            digest = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).decode().rstrip("=")
            writer.writerow([path, "sha256=" + digest, len(data)])
            archive.writestr(path, data)
        writer.writerow([f"{info}/RECORD", "", ""])
        archive.writestr(f"{info}/RECORD", record.getvalue())
    return filename


def build_wheel(wheel_directory, config_settings=None, metadata_directory=None):
    if sys.platform != "darwin" or platform.machine() != "arm64" or int(platform.mac_ver()[0].split(".")[0]) < 15:
        raise RuntimeError("BloodKit requires Apple Silicon macOS 15+ and arm64 Python")
    if not sp.check_output(["blood", "--version"], text=True).startswith("blood 0.0.23 "):
        raise RuntimeError("Building from source requires Blood 0.0.23")
    env = dict(os.environ, MACOSX_DEPLOYMENT_TARGET="15.0", BLOOD_CPU="generic")
    with tempfile.TemporaryDirectory() as tmp:
        for folder in modules():
            work = Path(tmp) / folder.name
            work.mkdir()
            for path in ("lib.blood", "package.blood", "build.sh"):
                (work / path).write_bytes((folder / path).read_bytes())
            sp.run(["sh", "build.sh"], cwd=work, env=env, check=True, stdout=sys.stderr)
        return pack_wheel(wheel_directory, Path(tmp))
