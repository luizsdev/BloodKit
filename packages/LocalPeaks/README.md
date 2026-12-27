# LocalPeaks

Find local maxima including flat peaks.

A flat peak returns its lower midpoint. Endpoints are excluded. Output contains indices. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from localpeaks import run

assert run([0, 5, 5, 1, 7, 2]) == [1, 4]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py LocalPeaks` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int32Array([0, 5, 5, 1, 7, 2]));
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_localpeaks(data:[i32], mut out:[u64]) -> u64
```

Use the generated **build/localpeaks.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
