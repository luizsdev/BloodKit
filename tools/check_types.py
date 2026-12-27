"""Compile and run examples against an unpacked local npm candidate, without installs."""
from pathlib import Path
import re
import subprocess as sp
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
version = (root / "tools/version.txt").read_text().strip()
package = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "dist" / f"bloodkit-{version}.tgz"

with tempfile.TemporaryDirectory() as tmp:
    cwd = Path(tmp)
    target = cwd / "node_modules/bloodkit"
    target.mkdir(parents=True)
    sp.run(["tar", "-xzf", package, "--strip-components=1", "-C", target], check=True)
    code = [re.search(r"```ts\n(.*?)```", (target / "README.md").read_text(), re.S).group(1)]
    examples = sorted((root / "packages").glob("*/example.js"))
    for example in examples:
        title = example.parent.name
        js = example.read_text()
        args = re.search(r"const result = run\((.*)\);", js).group(1)
        result = re.search(r"result instanceof (\w+)", js).group(1)
        code.append(f"""import {title} = require('bloodkit/{title}');
{{
  const direct: {result} = {title}({args});
  const viaRoot: {result} = kit.{title}({args});
  if ({title} !== kit.{title} || !(direct instanceof {result}) ||
      String(direct) !== String(viaRoot)) throw Error('{title}');
}}""")
    code.append("""
distance('🐱', Uint32Array.of(0x1f431));
if (false) {
  // @ts-expect-error byte input required
  kit.LineIndex(new Int32Array(2));
  // @ts-expect-error numeric parameters cannot be BigInts
  GridSnap(new Int32Array(2), 1n);
  // @ts-expect-error both sequences required
  distance('a');
  // @ts-expect-error 64-bit results contain BigInts
  const wrong: number = distance('a', 'b')[0];
  // @ts-expect-error root properties are getters
  kit.TextDistance = distance;
}""")
    (cwd / "examples.cts").write_text("\n".join(code))
    sp.run(["tsc", "--strict", "--target", "ES2020", "--module", "NodeNext",
            "--typeRoots", "./empty", "examples.cts"], cwd=cwd, check=True)
    sp.run(["node", "examples.cjs"], cwd=cwd, check=True)
    print(f"TypeScript examples passed for {len(examples)} modules.")
