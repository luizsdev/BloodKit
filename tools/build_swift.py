"""Maintainer build only. SwiftPM consumes the prebuilt static XCFramework."""
import json
import os
from pathlib import Path
import plistlib
import shutil
import subprocess as sp
import tempfile

root = Path(__file__).resolve().parents[1]
sources = sorted((root / "packages").glob("*/lib.blood"))
if len(sources) != 46 or not sp.check_output(["blood", "--version"], text=True).startswith("blood 0.0.23 "):
    raise SystemExit("Expected 46 kernels and Blood 0.0.23")
vendor = root / "Vendor"
vendor.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=vendor) as tmp:
    work = Path(tmp)
    symbols = ["bk_" + p.parent.name.lower() for p in sources]
    (work / "package.blood").write_text(
        'Package {\n name: "bloodkit"\n version: "0.1.0"\n ffi: Ffi { symbols: '
        + json.dumps(symbols) + ' }\n}\n')
    body = ["namespace bloodkit"]
    for src in sources:
        first, rest = src.read_text().split("\n", 1)
        if first.strip() != "namespace " + src.parent.name.lower():
            raise ValueError(src)
        body.append(rest)
    (work / "lib.blood").write_text("\n".join(body))
    framework = work / "CBloodKit.xcframework"
    target = framework / "macos-arm64"
    headers = target / "Headers"
    headers.mkdir(parents=True)
    header = headers / "CBloodKit.h"
    archive = target / "libCBloodKit.a"
    sp.run(["blood", "build", "bloodkit", "--release", "--emit", "staticlib",
            "--rt-prefix", "bloodkit", "--emit-header", header, "-o", archive],
           cwd=work, check=True, env=dict(os.environ, BLOOD_CPU="generic", MACOSX_DEPLOYMENT_TARGET="15.0"))
    if not all(f" {symbol}(" in header.read_text() for symbol in symbols):
        raise RuntimeError("Missing exports")
    (headers / "module.modulemap").write_text('module CBloodKit { header "CBloodKit.h" export * }\n')
    library = dict(LibraryIdentifier=target.name, LibraryPath=archive.name, HeadersPath=headers.name,
                   SupportedArchitectures=["arm64"], SupportedPlatform="macos")
    (framework / "Info.plist").write_bytes(plistlib.dumps(dict(
        AvailableLibraries=[library], CFBundlePackageType="XFWK", XCFrameworkFormatVersion="1.0")))
    runtime = Path(os.environ.get("BLOOD_HOME", Path.home() / ".blood")) / "default"
    notices = vendor / "Blood"
    notices.mkdir(exist_ok=True)
    for name in ("LICENSE", "THIRD-PARTY-NOTICES.md", "UNICODE-LICENSE.txt"):
        shutil.copyfile(runtime / name, notices / name)
    dest = vendor / framework.name
    if dest.exists():
        dest.rename(work / "previous")
    framework.rename(dest)
