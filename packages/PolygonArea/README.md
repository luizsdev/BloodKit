# PolygonArea

Measure signed polygon area without floating-point rounding.

Flat signed 16-bit XY pairs with at least three vertices. Implicit closing edge. Returns twice the signed area. Positive is counterclockwise for upward Y. Output capacity in elements for N input elements is `1`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from polygonarea import run

assert run([0, 0, 3, 0, 0, 3]) == [9]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py PolygonArea` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int16Array([0, 0, 3, 0, 0, 3]));
console.log(result); // BigInt64Array
```

## Native API

```blood
bk_polygonarea(data:[i16], mut out:[i64]) -> u64
```

Use the generated **build/polygonarea.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
