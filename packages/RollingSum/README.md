# RollingSum

Calculate sliding window totals over signed sensor readings.

Pass Int32 samples and a positive window up to 2^31−1. Only complete windows produce output. Reserve one Int64 per input sample. Uses a running sum with constant extra state.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from rollingsum import totals

assert totals([5, -4, 6, 8], 2) == [1, 2, 14]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py RollingSum` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int32Array([5, -4, 6, 8]), 2);
console.log(result); // BigInt64Array
```

## Native API

```blood
bk_rollingsum(values:[i32], window:u64, mut out:[i64]) -> u64
```

Use the generated **build/rollingsum.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
