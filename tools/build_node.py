"""Compile a Node-API addon against each selected package's generated C header."""
import os
from pathlib import Path
import re
import subprocess as sp
import sys

root = Path(__file__).resolve().parents[1]
prefix = Path(sp.check_output(["node", "-p", "process.execPath"], text=True).strip()).parents[1]
include = Path(os.environ.get("NODE_INCLUDE", prefix / "include/node"))
if not (include / "node_api.h").is_file():
    sys.exit("Set NODE_INCLUDE to the directory containing node_api.h")
types = {"u8": "uint8", "u32": "uint32", "i16": "int16", "i32": "int32",
         "i64": "int64", "u64": "uint64"}
bounds = {"u8": (0, 255), "i32": (-2147483648, 2147483647), "u64": (0, 9007199254740991)}
template = (root / "tools/addon.c.in").read_text()


def build(directory):
    name = directory.name.lower()
    sp.run(["./build.sh"], cwd=directory, check=True)
    code = (directory / "lib.blood").read_text()
    signature = re.search(r"pub fn bk_\w+\((.+?)\) -> u64", code).group(1)
    params = [item.split(":")[1].strip() for item in signature.split(",")]
    result = types[params.pop().strip("[]")]
    checks, args = [], []
    for i, param in enumerate(params, 1):
        if param.startswith("["):
            kind = types[param.strip("[]")]
            label = ("Big" if "64" in kind else "") + kind.capitalize() + "Array"
            checks.append(f'    INPUT({i}, {kind}, "{label}");')
            args.extend([f"ptr{i}", f"len{i}"])
        else:
            lo, hi = bounds[param]
            checks.append(f"    NUMBER({i}, {lo}, {hi});")
            args.append(f"({types[param]}_t)num{i}")
    content = (template.replace("@NAME@", name).replace("@COUNT@", str(len(params)))
               .replace("@CHECK@", "\n".join(checks)).replace("@ARGS@", ", ".join(args))
               .replace("@RESULT@", result).replace("@TYPED@", ("big" if "64" in result else "") + result))
    (directory / "build/addon.c").write_text(content)
    flags = (["-bundle", "-undefined", "dynamic_lookup", "-Wl,-rpath,@loader_path"]
             if sys.platform == "darwin" else ["-shared", "-fPIC", "-Wl,-rpath,$ORIGIN"])
    sp.run(["cc", "-O2", "-std=c11", "-Wall", "-Wextra", "-I", str(include), *flags,
            "build/addon.c", "-Lbuild", "-l" + name, "-o", "build/binding.node"],
           cwd=directory, check=True)


packages = {d.name: d for d in (root / "packages").iterdir() if d.is_dir()}
for title in sys.argv[1:] or sorted(packages):
    if title not in packages:
        sys.exit("Unknown package: " + title)
    build(packages[title])
