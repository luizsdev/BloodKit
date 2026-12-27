"""Generate CommonJS declarations from the same kernel signatures as build_node.py."""
from pathlib import Path
import re

arrays = {"u8": "Uint8Array", "u32": "Uint32Array", "i16": "Int16Array",
          "i32": "Int32Array", "i64": "BigInt64Array", "u64": "BigUint64Array"}


def declaration(folder):
    title = folder.name
    source = (folder / "lib.blood").read_text()
    signature = re.search(r"pub fn bk_\w+\((.+?)\) -> u64", source).group(1)
    params = [item.strip().split(":") for item in signature.split(",")]
    result = arrays[params.pop()[1].strip("[]")]
    args = []
    for name, kind in params:
        ts = arrays[kind[1:-1]] if kind.startswith("[") else "number"
        if title == "TextDistance":
            ts = "string | " + ts
        args.append(f"{name}: {ts}")
    summary = (folder / "README.md").read_text().splitlines()[2]
    return (f"/** {summary} */\n"
            f"declare function {title}({', '.join(args)}): {result};\n"
            f"export = {title};\n")


if __name__ == "__main__":
    for src in sorted((Path(__file__).resolve().parents[1] / "packages").glob("*/lib.blood")):
        src.with_name("index.d.ts").write_text(declaration(src.parent))
