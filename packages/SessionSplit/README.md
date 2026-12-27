# SessionSplit

Group events into sessions by inactivity.

Input timestamps must be nondecreasing. Option is the largest gap within a session. Returns half-open index pairs. Output capacity in elements for N input elements is `2*N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from sessionsplit import run

assert run([1, 4, 10, 11], 3) == [0, 2, 2, 4]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py SessionSplit` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int32Array([1, 4, 10, 11]), 3);
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_sessionsplit(data:[i32], option:u64, mut out:[u64]) -> u64
```

Use the generated **build/sessionsplit.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
