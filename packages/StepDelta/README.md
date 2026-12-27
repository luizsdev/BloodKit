# StepDelta

Measure signed changes at a configurable lag.

Option is a positive lag. Returns 64-bit differences without Int32 overflow. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from stepdelta import run

assert run([2147483647, 0, -2147483648], 2) == [-4294967295]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py StepDelta` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int32Array([2147483647, 0, -2147483648]), 2);
console.log(result); // BigInt64Array
```

## Native API

```blood
bk_stepdelta(data:[i32], option:u64, mut out:[i64]) -> u64
```

Use the generated **build/stepdelta.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
