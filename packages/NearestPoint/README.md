# NearestPoint

Find the closest point to a pointer location.

Flat signed 16-bit XY pairs and one target XY pair. Returns first nearest point index and squared distance. Empty input returns no values. Output capacity in elements for N input elements is `2`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from nearestpoint import run

assert run([0, 0, 5, 4, 8, 8], [4, 4]) == [1, 1]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py NearestPoint` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int16Array([0, 0, 5, 4, 8, 8]), new Int16Array([4, 4]));
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_nearestpoint(data:[i16], other:[i16], mut out:[u64]) -> u64
```

Use the generated **build/nearestpoint.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
