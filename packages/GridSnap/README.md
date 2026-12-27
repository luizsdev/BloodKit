# GridSnap

Snap signed coordinates to the nearest grid line.

Option is spacing from 1 to 2147483647. Halfway ties round away from zero. Int64 output handles snapped values beyond Int32. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from gridsnap import run

assert run([-15, -1, 5, 21], 10) == [-20, 0, 10, 20]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py GridSnap` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int32Array([-15, -1, 5, 21]), 10);
console.log(result); // BigInt64Array
```

## Native API

```blood
bk_gridsnap(data:[i32], option:u64, mut out:[i64]) -> u64
```

Use the generated **build/gridsnap.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
